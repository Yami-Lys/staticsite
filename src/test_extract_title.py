import unittest
from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):

    def test_basic(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_strips_whitespace(self):
        self.assertEqual(extract_title("#   Hello World   "), "Hello World")

    def test_multiline_finds_h1(self):
        md = "Some text\n# My Title\nMore text"
        self.assertEqual(extract_title(md), "My Title")

    def test_h1_must_have_space(self):
        # ##Header without space should not match
        with self.assertRaises(Exception):
            extract_title("##No space")

    def test_h2_not_matched(self):
        with self.assertRaises(Exception):
            extract_title("## Not an h1")

    def test_no_header_raises(self):
        with self.assertRaises(Exception):
            extract_title("just some text with no header")

    def test_empty_string_raises(self):
        with self.assertRaises(Exception):
            extract_title("")

    def test_first_h1_returned(self):
        md = "# First\n# Second"
        self.assertEqual(extract_title(md), "First")


if __name__ == "__main__":
    unittest.main()