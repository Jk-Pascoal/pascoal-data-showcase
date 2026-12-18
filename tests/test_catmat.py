import unittest
from case_catmat.evaluate import connected_groups, git_blob_sha, keyword, majority, normalize

class CaseTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(normalize(" VÁLVULA-DIAFRAGMA  2\" "), "valvula diafragma 2")
    def test_connected_components(self):
        rows = [("1", "same", "31", "A", "Ativo"),
                ("2", "other", "31", "A", "Ativo"),
                ("3", "other", "43", "B", "Ativo"),
                ("4", "differ", "48", "C", "Ativo")]
        groups = connected_groups(rows)
        self.assertEqual(groups[0], groups[2])
        self.assertNotEqual(groups[0], groups[3])
    def test_baseline_fallback(self):
        self.assertEqual(majority(["48", "31", "31"]), "31")
        self.assertEqual(keyword("bomba hidraulica", "48"), "43")
        self.assertEqual(keyword("bomba valvula", "31"), "31")
    def test_git_blob_hash(self):
        self.assertEqual(git_blob_sha(b""), "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391")
