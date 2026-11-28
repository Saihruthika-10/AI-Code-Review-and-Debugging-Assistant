import unittest
from utils.code_analyzer import analyze_python

class CodeAnalyzerTests(unittest.TestCase):
    def test_valid_python(self):
        result = analyze_python("def add(a, b):\n    return a + b\n")
        self.assertTrue(result["syntax_valid"])
        self.assertEqual(result["functions"], 1)

    def test_invalid_python(self):
        result = analyze_python("def broken(:\n    pass")
        self.assertFalse(result["syntax_valid"])
        self.assertIsNotNone(result["syntax_error"])

    def test_flags_eval(self):
        result = analyze_python("value = eval('1 + 1')")
        self.assertTrue(any("eval()" in item for item in result["findings"]))

if __name__ == "__main__":
    unittest.main()
