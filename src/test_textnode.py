import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node = TextNode("This is a link node", TextType.LINK, "https://google.com")
        node1 = TextNode("This is a link node", TextType.BOLD, "https://google.com")
        self.assertNotEqual(node, node1)
    
    def test_image(self):
        node = TextNode("Image", TextType.IMAGE)
        node1 = TextNode("Image", TextType.IMAGE, "./image.png")
        self.assertNotEqual(node, node1)

if __name__ == "__main__":
    unittest.main()