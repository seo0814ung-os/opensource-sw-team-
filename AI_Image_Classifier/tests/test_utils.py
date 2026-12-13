import unittest

from src.classifier import parse_labels


class ParseLabelsTests(unittest.TestCase):
    def test_trims_spaces_and_removes_empty_items(self):
        self.assertEqual(parse_labels(" 고양이, , 강아지 "), ["고양이", "강아지"])

    def test_removes_case_insensitive_duplicates(self):
        self.assertEqual(parse_labels("Cat, cat, DOG"), ["Cat", "DOG"])

    def test_empty_input(self):
        self.assertEqual(parse_labels(" , "), [])

    def test_non_string_input(self):
        self.assertEqual(parse_labels(None), [])


if __name__ == "__main__":
    unittest.main()
