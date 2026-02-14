import unittest

from page_generation import extract_title

class TestGettingHeader(unittest.TestCase):
    def test_happy_path(self):
        md = """# Heading 1
Heading not heading"""
        self.assertEqual(
            extract_title(md),
            "Heading 1",
        )
    
    def test_no_heading(self):
        md = """ Heading 1
Heading not heading"""
        with self.assertRaises(Exception) as context:
            extract_title(md),
            Exception("No headings in the markdown"),  
        self.assertEqual(str(context.exception), "No headings in the markdown")
    
    def test_other_headings_with_h1(self):
        md = """# Heading 1
## Heading not heading"""
        self.assertEqual(
            extract_title(md),
            "Heading 1",
        )