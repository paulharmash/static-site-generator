import unittest

from blocks import markdown_to_blocks
from blocks import markdown_to_html_node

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

class TestBlockToHTML(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
    ```
    This is text that _should_ remain
    the **same** even with inline stuff
    ```
    """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
    
    def test_heading_levels(self):
        md = """
# H1

## H2

### H3

#### H4

##### H5

###### H6
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div>"
            "<h1>H1</h1><h2>H2</h2><h3>H3</h3><h4>H4</h4><h5>H5</h5><h6>H6</h6>"
            "</div>",
        )

    def test_quote_block(self):
        md = """
> This is a quote
> with two lines
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><blockquote>This is a quote\nwith two lines</blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- one
- two with **bold**
- three
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ul>"
            "<li>one</li>"
            "<li>two with <b>bold</b></li>"
            "<li>three</li>"
            "</ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. one
2. two with _italic_
3. three
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ol>"
            "<li>one</li>"
            "<li>two with <i>italic</i></li>"
            "<li>three</li>"
            "</ol></div>",
        )

    def test_mixed_blocks(self):
        md = """
# Title

> quoted `code`

- a
- b

1. c
2. d
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div>"
            "<h1>Title</h1>"
            "<blockquote>quoted <code>code</code></blockquote>"
            "<ul><li>a</li><li>b</li></ul>"
            "<ol><li>c</li><li>d</li></ol>"
            "</div>",
        )