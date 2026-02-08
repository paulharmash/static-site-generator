import unittest

from extract_links import extract_markdown_images, extract_markdown_links

class TestExtractLinks(unittest.TestCase):
    def test_image_extraction(self):
        matches = extract_markdown_images(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_link_extraction(self):
        matches = extract_markdown_links(
        "This is text with an [link](https://google.com)"
        )
        self.assertListEqual([("link", "https://google.com")], matches)

    def test_no_image_in_test(self):
        matches = extract_markdown_images(
        "This is text with an image https://i.imgur.com/zjjcJKZ.png"    
        )
        self.assertEqual([], matches)

    def test_no_link_in_test(self):
        matches = extract_markdown_links(
        "This is text with an link https://google.com" 
        )
        self.assertEqual([], matches)