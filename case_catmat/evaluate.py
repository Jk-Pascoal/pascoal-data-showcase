"""Independent CATMAT group classification benchmark; not Pascoal Data core."""
import argparse
import csv
import hashlib
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import make_pipeline

ROOT = Path(__file__).resolve().parent
REVISION = "6f5831473e3c52d4434658b4ebd2ab63bac6f758"
SOURCES = {
    "31": ("materiais-grupo-31-rolamentos_mancais.csv", "bcc8b73e63d4b14f008da51c0619a06bad9b55b8"),
    "43": ("materiais-grupo-43-bombas_compressores.csv", "bb25e0615995dcd0a67c3feefe39343d01d67fb1"),
    "48": ("materiais-grupo-48-valvulas.csv", "b2df91382b17269a38f957c54385d3770c8c8211"),
}
LABELS = list(SOURCES)
SEED = 42
FOLDS = 5
TOKEN_RULES = {"31": r"\b(?:rolamentos?|manca(?:l|is))\b",
               "43": r"\b(?:bombas?|compressores?|compressor)\b",
               "48": r"\b(?:valvulas?|registros?)\b"}


def git_blob_sha(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def normalize(text):
    text = unicodedata.normalize("NFKD", text.casefold())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return " ".join(re.findall(r"[a-z0-9]+", text))


def load_records(data_dir, download=False):
    records = []
    for label, (name, digest) in SOURCES.items():
        path = data_dir / name
        if not path.exists() and download:
            data_dir.mkdir(parents=True, exist_ok=True)
            url = f"https://raw.githubusercontent.com/ant-rod-silva/catmat_compras_gov_pub/{REVISION}/csv/{name}"
            with urlopen(url, timeout=60) as response:
                payload = response.read()
            if git_blob_sha(payload) != digest:
                raise ValueError(f"Source integrity mismatch: {name}")
            path.write_bytes(payload)
        if git_blob_sha(path.read_bytes()) != digest:
            raise ValueError(f"Source integrity mismatch: {name}")
        with path.open(encoding="utf-8-sig", newline="") as file:
            for row in csv.DictReader(file):
                if row["Grupo"].split(":")[0].strip() != label:
                    raise ValueError("Unexpected source label")
                desc = normalize(row["Descrição do Item"])
                pdm = row["PDM"].split(":")[0].strip()
                code = row["Código do Item"].strip()
                if not desc or not pdm or not code:
                    raise ValueError("Empty required field")
                records.append((code, desc, label, pdm, row["Status"].strip()))
    if len({r[0] for r in records}) != len(records):
        raise ValueError("Duplicate item identifiers")
    return records


def connected_groups(records):
    """Keep identical normalized descriptions AND PDM codes together."""
    parent = list(range(len(records)))
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    seen = {}
    for i, (_, text, _, pdm, _) in enumerate(records):
        for key in (("text", text), ("pdm", pdm)):
            if key in seen:
                parent[root(i)] = root(seen[key])
            else:
                seen[key] = i
    return np.array([root(i) for i in range(len(records))])


def majority(labels):
    counts = Counter(labels)
    return min(counts, key=lambda label: (-counts[label], label))


def keyword(text, fallback):
    hits = [label for label, pattern in TOKEN_RULES.items() if re.search(pattern, text)]
    return hits[0] if len(hits) == 1 else fallback


def summarize(actual, pred):
    return {
        "accuracy": round(float(accuracy_score(actual, pred)), 6),
        "macro_f1": round(float(f1_score(actual, pred, labels=LABELS, average="macro", zero_division=0)), 6),
        "confusion_matrix": confusion_matrix(actual, pred, labels=LABELS).tolist(),
    }


def evaluate(records):
    X = np.array([r[1] for r in records])
    y = np.array([r[2] for r in records])
    pdms = np.array([r[3] for r in records])
    groups = connected_groups(records)
    split = StratifiedGroupKFold(n_splits=FOLDS, shuffle=True, random_state=SEED)
    predictions = {m: np.empty(len(y), dtype="<U2") for m in ("majority", "keywords", "tfidf_logistic")}
    confidence = np.zeros(len(y))
    seen = np.zeros(len(y), dtype=int)
    per_fold = []
    for fold, (train, test) in enumerate(split.split(X, y, groups), start=1):
        assert set(groups[train]).isdisjoint(groups[test])
        assert set(pdms[train]).isdisjoint(pdms[test])
        assert set(X[train]).isdisjoint(X[test])
        if set(y[train]) != set(LABELS) or set(y[test]) != set(LABELS):
            raise ValueError("Missing class in a fold")
        baseline = majority(y[train])
        predictions["majority"][test] = baseline
        predictions["keywords"][test] = [keyword(text, baseline) for text in X[test]]
        model = make_pipeline(
            TfidfVectorizer(analyzer="char", ngram_range=(3, 5), min_df=2, sublinear_tf=True),
            LogisticRegression(C=1.0, max_iter=1000, random_state=SEED),
        )
        model.fit(X[train], y[train])
        predictions["tfidf_logistic"][test] = model.predict(X[test])
        confidence[test] = model.predict_proba(X[test]).max(axis=1)
        seen[test] += 1
        per_fold.append({"fold": fold, "train": len(train), "test": len(test),
                         "test_support": dict(sorted(Counter(y[test]).items())),
                         "model_macro_f1": summarize(y[test], predictions["tfidf_logistic"][test])["macro_f1"]})
    assert np.all(seen == 1)
    report = {"dataset": "CATMAT historical public mirror (2018-10-01/02)", "source_revision": REVISION,
              "source_hashes": {k: v[1] for k, v in SOURCES.items()},
              "records": len(records), "support": dict(sorted(Counter(y).items())),
              "status": dict(sorted(Counter(r[4] for r in records).items())),
              "unique_normalized_descriptions": len(set(X)), "unique_pdms": len(set(pdms)),
              "connected_groups": len(set(groups)), "classes_in_order": LABELS,
              "folds": per_fold, "seed": SEED,
              "metrics": {m: summarize(y, pred) for m, pred in predictions.items()}}
    for threshold in (0.60, 0.80, 0.90):
        mask = confidence >= threshold
        report.setdefault("selective_review", []).append({
            "threshold": threshold, "coverage": round(float(mask.mean()), 6),
            "suggested": int(mask.sum()), "review": int((~mask).sum()),
            "suggestion_accuracy": round(float(accuracy_score(y[mask], predictions["tfidf_logistic"][mask])), 6) if mask.any() else None})
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data")
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--output", type=Path, default=ROOT / "results.json")
    args = parser.parse_args()
    result = evaluate(load_records(args.data_dir, args.download))
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
