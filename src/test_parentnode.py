import unittest

from leafnode import LeafNode
from parentnode import ParentNode

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        ) 

    def test_parentnode_constructor_sets_attributes(self):
        child_node = LeafNode("span", "child")
        node = ParentNode("div", [child_node])
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.children, [child_node])
        self.assertEqual(node.props, None)

    def test_parent_to_html_no_tag_raises(self):
        child_node = LeafNode("span", "child")
        node = ParentNode(None, [child_node])
        with self.assertRaises(ValueError):
            node.to_html()
    
    def test_parent_to_html_no_children_raises(self):
        child_node = LeafNode("span", "child")
        node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_multiple_children(self):
        n1 = LeafNode("b", "Bold")
        n2 = LeafNode(None, " text ")
        n3 = LeafNode("i", "italic")
        parent = ParentNode("p", [n1, n2, n3])
        self.assertEqual(
            parent.to_html(),
            "<p><b>Bold</b> text <i>italic</i></p>",
        )
    
    def test_to_html_with_props(self):
        child = LeafNode(None, "hi")
        parent = ParentNode("div", [child], {"class": "box", "id": "main"})
        self.assertEqual(
            parent.to_html(),
            '<div class="box" id="main">hi</div>',
        )

    def test_to_html_deep_nesting(self):
        inner = ParentNode("span", [LeafNode(None, "deep")])
        middle = ParentNode("div", [inner])
        outer = ParentNode("section", [middle])
        self.assertEqual(
            outer.to_html(),
            "<section><div><span>deep</span></div></section>",
        )
    
    def test_to_html_with_empty_children_list(self):
        parent = ParentNode("div", [])
        self.assertEqual(parent.to_html(), "<div></div>")

    def test_to_html_child_text_only(self):
        child = LeafNode(None, "hello")
        parent = ParentNode("p", [child])
        self.assertEqual(parent.to_html(), "<p>hello</p>")
    