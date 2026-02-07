import unittest

from split_delimiter import split_nodes_delimiter
from textnode import TextNode, TextType

class TestSplitDelimeter(unittest.TestCase):
    def test_bold_delimeter(self):
        old_nodes = [TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT)] 
        result = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(result, 
                         [TextNode("This is text with a ", TextType.TEXT), 
                          TextNode("bolded phrase", TextType.BOLD), 
                          TextNode(" in the middle", TextType.TEXT),]
                          )

    def test_italic_delimeter(self):
        old_nodes = [TextNode("This is text with a _italic phrase_ in the middle", TextType.TEXT)] 
        result = split_nodes_delimiter(old_nodes, "_", TextType.ITALIC)
        self.assertEqual(result, 
                         [TextNode("This is text with a ", TextType.TEXT), 
                          TextNode("italic phrase", TextType.ITALIC), 
                          TextNode(" in the middle", TextType.TEXT),]
                          )

    def test_code_delimeter(self):
        old_nodes = [TextNode("This is text with a `code` in the middle", TextType.TEXT)] 
        result = split_nodes_delimiter(old_nodes, "`", TextType.CODE)
        self.assertEqual(result, 
                         [TextNode("This is text with a ", TextType.TEXT), 
                          TextNode("code", TextType.CODE), 
                          TextNode(" in the middle", TextType.TEXT),]
                          )

    def test_delimeter_not_in_text(self):
        old_nodes = [TextNode("This is text with a `code` in the middle", TextType.TEXT)] 
        result = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        assert len(result) == 1
        assert result[0] is old_nodes[0]
        assert result[0].text == "This is text with a `code` in the middle"
        assert result[0].text_type == TextType.TEXT
        
    def test_delimeter_not_matching(self):
        old_nodes = [TextNode("This is text with a `code in the middle", TextType.TEXT)] 
        with self.assertRaises(ValueError):
            split_nodes_delimiter(old_nodes, "`", TextType.CODE)

    def test_several_identical_delimeters(self):
        old_nodes = [TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT),
                     TextNode("This is text with a **bolded phrase** in the middle - 1", TextType.TEXT)
                     ] 
        result = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(result, 
                         [TextNode("This is text with a ", TextType.TEXT), 
                          TextNode("bolded phrase", TextType.BOLD), 
                          TextNode(" in the middle", TextType.TEXT),
                          TextNode("This is text with a ", TextType.TEXT), 
                          TextNode("bolded phrase", TextType.BOLD), 
                          TextNode(" in the middle - 1", TextType.TEXT),]
                          )

    def test_several_non_identical_delimeters(self):
        old_nodes = [TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT),
                     TextNode("This is text with a _italic phrase_ in the middle", TextType.TEXT)
                     ] 
        result = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(result, 
                        [TextNode("This is text with a ", TextType.TEXT),
                        TextNode("bolded phrase", TextType.BOLD),
                        TextNode(" in the middle", TextType.TEXT),
                        TextNode("This is text with a _italic phrase_ in the middle", TextType.TEXT),]
                        )
    