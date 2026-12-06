import unittest
from journal_analysis import summarize
class TestJournal(unittest.TestCase):
    def test_error(self): self.assertEqual(summarize(['{"PRIORITY":3}'])["unknown"]["errors"],1)
    def test_warning(self): self.assertEqual(summarize(['{"PRIORITY":4}'])["unknown"]["errors"],0)
    def test_unit(self): self.assertIn("api",summarize(['{"_SYSTEMD_UNIT":"api"}']))
    def test_empty(self): self.assertEqual(summarize([]),{})
    def test_blank(self): self.assertEqual(summarize([" "]),{})
    def test_invalid(self):
        with self.assertRaises(ValueError): summarize(['{"PRIORITY":9}'])
