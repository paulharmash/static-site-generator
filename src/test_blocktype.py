import unittest

from blocktype import BlockType, block_to_block_type

class TestBlockType(unittest.TestCase):
    def test_headings(self):
        block = "# Heading"
        self.assertEqual(
            BlockType.HEADING,
            block_to_block_type(block)
        )
    
    def test_code(self):
        block = """```
Some code
```"""
        self.assertEqual(
            BlockType.CODE,
            block_to_block_type(block)
        )   

    def test_quote(self):
        block = """> Some quote
>Some other quote"""
        self.assertEqual(
            BlockType.QUOTE,
            block_to_block_type(block)
        )       

    def test_unordered_list(self):
        block = """- Some unordered list
- More of an unordered list"""
        self.assertEqual(
            BlockType.UNORDERED_LIST,
            block_to_block_type(block)
        )
    
    def test_ordered_list(self):
        block = """1. First item
2. Second item"""
        self.assertEqual(
            BlockType.ORDERED_LIST,
            block_to_block_type(block)
        )

    def test_paragraph(self):
        block = "Some random text"
        self.assertEqual(
            BlockType.PARAGRAPH,
            block_to_block_type(block)
        )

    def test_paragraph_as_fallback(self):
        block = """Some random text
1. With kind of ordered list
> And a quote"""
        self.assertEqual(
            BlockType.PARAGRAPH,
            block_to_block_type(block)
        )