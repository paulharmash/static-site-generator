import unittest

from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode(None, None, None, {"href": "https://www.google.com", "target": "_blank"})
        node2 = HTMLNode(None, None, None, {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node = HTMLNode(None, None, None, {"href": "https://www.google.com"})
        node2 = HTMLNode(None, None, None, {"href": "https://www.google.com", "target": "_blank"})
        self.assertNotEqual(node, node2)

    def test_eq_long(self):
        node = HTMLNode(None, None, None, {"href": "https://www.google.com", "target": "_blank", "test": "white"})
        node2 = HTMLNode(None, None, None, {"href": "https://www.google.com", "target": "_blank", "test": "white"})
        self.assertEqual(node, node2)   

    def test_constructor_sets_attributes(self):
        node = HTMLNode(
            tag="a",
            value="Click me",
            children=["child1"],
            props={"href": "https://example.com"},
        )
        self.assertEqual(node.tag, "a")
        self.assertEqual(node.value, "Click me")
        self.assertEqual(node.children, ["child1"])
        self.assertEqual(node.props, {"href": "https://example.com"})

    def test_props_to_html_multiple(self):
        node = HTMLNode(
            tag="a",
            value="Google",
            props={
                "href": "https://www.google.com",
                "target": "_blank",
            },
        )
        result = node.props_to_html()

        self.assertIn(' href="https://www.google.com"', result)
        self.assertIn(' target="_blank"', result)
        self.assertTrue(result.startswith(" "))

    def test_props_to_html_none(self):
        node = HTMLNode(tag="p", value="Hello", props=None)
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_empty_dict(self):
        node = HTMLNode(tag="p", value="Hello", props={})
        self.assertEqual(node.props_to_html(), "")

    def test_to_html_not_implemented(self):
        node = HTMLNode(tag="p", value="Hello")
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_repr_contains_key_fields(self):
        node = HTMLNode(
            tag="p",
            value="Hello",
            children=[],
            props={"class": "greeting"},
        )
        rep = repr(node)
        self.assertIn("HTMLNode", rep)
        self.assertIn("p", rep)
        self.assertIn("Hello", rep)
        self.assertIn("class", rep)

if __name__ == "__main__":
    unittest.main()
