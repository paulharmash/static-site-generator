import unittest

from extract_links import extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link
from textnode import TextNode, TextType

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

class TestSplitImagesAndLinks(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )
    
    def test_split_links(self):
        node = TextNode(
            "This is text with a [link](https:google.com) and another [second link](https:facebook.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https:google.com"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINK, "https:facebook.com"),
            ],
            new_nodes,
        )
    
    def test_split_images_already_image(self):
        node = TextNode(
            "image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png",
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )
    
    def test_split_image_no_image(self):
        node = TextNode(
            "This is text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual([
            TextNode("This is text", TextType.TEXT)
            ], 
        new_nodes)

    def test_split_link_already_link(self):
        node = TextNode(
            "link", TextType.LINK, "https:google.com",
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("link", TextType.LINK, "https:google.com"),
            ],
            new_nodes,
        )
    
    def test_split_link_no_link(self):
        node = TextNode(
            "This is text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual([
            TextNode("This is text", TextType.TEXT)
            ], 
        new_nodes)
    
    def test_split_image_single_image(self):
        node = TextNode("![image](https://example.com/image.png)", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://example.com/image.png")
            ], 
        new_nodes
        )

    def test_split_link_single_link(self):
        node = TextNode("[link](https:google.com)", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("link", TextType.LINK, "https:google.com")
            ], 
        new_nodes
        )

    def test_split_images_no_intervening_text(self):
        node = TextNode("![img1](url1)![img2](url2)", TextType.TEXT)
        new_node = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("img1", TextType.IMAGE, "url1"),
                TextNode("img2", TextType.IMAGE, "url2"),
            ],
            new_node,
        )

    def test_split_links_no_intervening_text(self):
        node = TextNode("[link1](url1)[link2](url2)", TextType.TEXT)
        new_node = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("link1", TextType.LINK, "url1"),
                TextNode("link2", TextType.LINK, "url2"),
            ],
            new_node,
        )

    def test_split_images_empty_text(self):
        node = TextNode("![](url1)", TextType.TEXT)
        new_node = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("", TextType.IMAGE, "url1"),
            ],
            new_node,
        )

    def test_split_links_empty_text(self):
        node = TextNode("[](url1)", TextType.TEXT)
        new_node = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("", TextType.LINK, "url1"),
            ],
            new_node,
        )