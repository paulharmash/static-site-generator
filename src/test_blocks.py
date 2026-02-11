import unittest

from blocks import markdown_to_blocks

class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    
    def test_only_one_element_exists(self):
        md = """
This is **bolded** paragraph
    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
            ],
        ) 
    
    def test_items_to_strip(self):
        md = """
This is **bolded** paragraph    

    This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line   

- This is a list   
 - with items
    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_leading_trailing_blank_lines(self):
        md = """

# Heading

    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "# Heading",
            ],
        )
    
    def test_multiple_blank_lines_between_blocks(self):
        md = """

First\n\n\n\nSecond

    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "First", 
                "Second",
            ],
        )

    def test_completely_empty_string(self):
        md = ""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [],
        )

    def test_whitespace_around_delimeter(self):
        md = """
First  \n \n  Second
    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "First", 
                "Second",
            ],
        ) 

    def test_list_only_markdown(self):
        md = """
- one\n- two\n- three
    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "- one\n- two\n- three", 
            ],
        ) 