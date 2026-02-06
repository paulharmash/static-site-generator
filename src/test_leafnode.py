import unittest

from leafnode import LeafNode
from textnode import TextNode, TextType, text_node_to_html_node

class TestLeafNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_contructor_sets_attributes(self):
        node = LeafNode(
            tag = "p",
            value = "Some text",
            props = {"style": "text-align:right"},
        )
        self.assertEqual(node.tag, "p")
        self.assertEqual(node.value, "Some text")
        self.assertEqual(node.props, {"style": "text-align:right"})
    
    def test_leafnode_to_html(self):
        node = LeafNode(
            tag = "p",
            value = "Some text",
            props = {"style": "text-align:right"},
        )
        result = node.to_html()

        self.assertIn("<p", result)
        self.assertIn("</p>", result)
        self.assertIn("Some text", result)
        self.assertIn(' style="text-align:right"', result)

    def test_leafnode_to_html_no_props(self):
        node = LeafNode(
            tag = "p",
            value = "Some cool text here",
        )
        result = node.to_html()

        self.assertIn("<p>", result)
        self.assertIn("</p>", result)
        self.assertIn("Some cool text here", result)

    def test_leaf_to_html_no_value_raises(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_TextNodeTEXT_to_LeafNode(self):
        text_node = TextNode("Some random text", TextType.TEXT)
        result = text_node_to_html_node(text_node)
        self.assertEqual(result.to_html(), "Some random text")

    def test_TextNodeBOLD_to_LeafNode(self):
        text_node = TextNode("Some random text", TextType.BOLD)
        result = text_node_to_html_node(text_node)
        self.assertEqual(result.to_html(), "<b>Some random text</b>")

    def test_TextNodeITALIC_to_LeafNode(self):
        text_node = TextNode("Some random text", TextType.ITALIC)
        result = text_node_to_html_node(text_node)
        self.assertEqual(result.to_html(), "<i>Some random text</i>")
    
    def test_TextNodeCODE_to_LeafNode(self):
        text_node = TextNode("Some random text", TextType.CODE)
        result = text_node_to_html_node(text_node)
        self.assertEqual(result.to_html(), "<code>Some random text</code>")

    def test_TextNodeLINK_to_LeafNode(self):
        text_node = TextNode("Some random text", TextType.LINK, "https://google.com")
        result = text_node_to_html_node(text_node)
        self.assertEqual(result.to_html(), '<a href="https://google.com">Some random text</a>')
    
    def test_TextNodeIMAGE_to_LeafNode(self):
        text_node = TextNode("Some random text", TextType.IMAGE, "/src/temp/image.png")
        result = text_node_to_html_node(text_node)
        self.assertEqual(result.to_html(), '<img src="/src/temp/image.png" alt="Some random text">')

if __name__ == "__main__":
    unittest.main()
