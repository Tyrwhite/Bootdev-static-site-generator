import unittest

from gencontent import extract_title


class TestGenContent(unittest.TestCase):
    def test_eq(self):
        md = """# Header

        This is another line with more content here.
        This is a second line with **bolded** content here.

        - This is a list
        - with items
        """
        title = extract_title(md)
        self.assertEqual(title, "Header")

    def test_not_eq(self):
        md = """# Header

        This is another line with more content here.
        This is a second line with **bolded** content here.

        - This is a list
        - with items
        """
        title = extract_title(md)
        self.assertNotEqual(title, "Title")

    def test_missing_h1(self):
        with self.assertRaises(Exception):
            extract_title(md)