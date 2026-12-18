# Pascoal Data

**Industrial Master Data Governance — Engineering, Intelligence and Trust**

Pascoal Data is an independent engineering initiative focused on the quality, consistency and traceability of industrial material master data (PDM/BOM).

## The challenge

Industrial catalogs often contain incomplete descriptions, inconsistent technical attributes and potential duplicates. Reliable governance requires more than similarity scores: it requires explicit evidence, reproducible checks and accountable human decisions.

## Our approach

- **Data quality:** structured diagnostics and technical consistency checks.
- **Evidence:** traceable findings and reproducible reports.
- **Governance:** recommendations that support, rather than replace, the material specialist.
- **Engineering:** deterministic validation and automated regression testing.

```mermaid
flowchart LR
    A[Industrial catalog] --> B[Quality diagnostics]
    B --> C[Evidence and recommendations]
    C --> D[Specialist evaluation]
```

## Demonstração pública independente / Independent public demo

A demonstração educacional abaixo ilustra a diferença entre liberar automaticamente um registro por haver descrição e encaminhá-lo para revisão com motivos verificáveis. Não reproduz algoritmos, taxonomias, parâmetros, arquitetura interna nem código do Pascoal Data.

```mermaid
flowchart LR
    A[Exemplo sintético] --> B{Atributos demonstrativos}
    B -->|Faltantes ou inconsistentes| C[Revisão com motivos]
    B -->|Presentes| D[Pronto para análise humana]
    C --> E[Especialista]
    D --> E
```

**[Abrir demonstração interativa online (Vercel)](https://pascoal-data-showcase.vercel.app)** — edite atributos, compare decisões, exporte evidências e explore o benchmark CATMAT. Também disponível como [arquivo HTML autônomo](docs/index.html) para uso offline.

**Executar a triagem com Python 3.11+ (somente biblioteca padrão):**

```bash
python demo/triage.py
python -m unittest discover -s tests -p test_triage.py -v
```

- [Dados fictícios](demo/materials.csv): oito casos construídos manualmente.
- [Implementação independente](demo/triage.py): regras deliberadamente simples, sem integração com o produto.
- [Testes](tests/test_triage.py): omissão de atributos, ausência de aprovação automática e avaliação comparativa.
- [Caso de portfólio](CASE.md): problema, abordagem, resultado e limites.

[![Demo tests](https://github.com/Jk-Pascoal/pascoal-data-showcase/actions/workflows/ci.yml/badge.svg)](https://github.com/Jk-Pascoal/pascoal-data-showcase/actions/workflows/ci.yml)

## Case com dados públicos reais / Public-data benchmark

[Classificação de grupos do CATMAT](case_catmat/README.md) — 1.596 registros históricos de rolamentos/mancais, bombas/compressores e válvulas, extraídos de um espelho público de 2018 com revisão e hashes fixados.

| Método | F1 macro | Acurácia |
|---|---:|---:|
| Baseline majoritário | 18,02% | 37,03% |
| Palavras-chave | 88,83% | 88,72% |
| TF-IDF + regressão logística | 95,48% | 95,36% |

Validação agrupada por PDM e descrição idêntica em cinco folds. São resultados **do experimento independente**, não de um benchmark do núcleo privado. Rótulos cadastrais históricos, sem garantia de generalização.

- [Proveniência, método e limites](case_catmat/README.md)
- [Código de reprodução](case_catmat/evaluate.py)
- [Resultado JSON](case_catmat/results.json)

## Development status

A structural proof of concept has demonstrated synthetic CSV ingestion, catalog diagnostics, report integrity verification and read-only triage. Operational interfaces and technical sufficiency validation are under development and evaluation.

Industrial-scale performance, production readiness and end-to-end human acceptance are not yet established.

## Public showcase

This repository presents a conceptual overview, a standalone synthetic demonstration and an independent historical public-data benchmark. The implementation and internal engineering records are maintained separately. No customer data or proprietary implementation is distributed here.

## Português

Pascoal Data é uma iniciativa de engenharia de dados voltada à governança de materiais industriais, com foco em qualidade cadastral, evidências verificáveis e apoio à decisão do especialista. O projeto está em desenvolvimento e validação; não se apresenta como uma solução industrial certificada.

**Engineering decisions should be supported by evidence, not merely by confidence.**
