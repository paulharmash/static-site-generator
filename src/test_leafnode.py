import unittest

from leafnode import LeafNode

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

if __name__ == "__main__":
    unittest.main()
