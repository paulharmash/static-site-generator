from blocktype import block_to_block_type, BlockType
from htmlnode import HTMLNode
from inline_conversion import text_to_textnodes
from parentnode import ParentNode
from textnode import text_node_to_html_node
from leafnode import LeafNode

def markdown_to_blocks(markdown):
    markdown = markdown.strip()  

    # split into lines first
    lines = markdown.split("\n")
    normalized_lines = []

    for line in lines:
        if line.strip() == "":
            # treat any whitespace-only line as a real blank
            normalized_lines.append("")
        else:
            normalized_lines.append(line)

    # re-join with '\n', now blank lines are truly empty
    normalized = "\n".join(normalized_lines)

    blocks = []
    for block in normalized.split("\n\n"):
        if block.strip() == "":
            continue
        block_lines = block.split("\n")
        cleaned_lines = [line.strip() for line in block_lines]
        cleaned_block = "\n".join(cleaned_lines)

        blocks.append(cleaned_block)
    return blocks

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        block_type = block_to_block_type(block)
        html_node = create_html_node(block, block_type) 
        children.append(html_node)
    return ParentNode("div", children)

def create_html_node(block, block_type):
    if block_type == BlockType.PARAGRAPH:
        split_block = block.split("\n")
        paragraph_text = " ".join(split_block)
        return ParentNode("p", text_to_children(paragraph_text))
    elif block_type == BlockType.HEADING:
        return define_heading_type(block)
    elif block_type == BlockType.CODE:
        lines = block.split("\n")
        code_text = "\n".join(lines[1:-1]) + "\n"
        code_node = ParentNode("code", [LeafNode(None, code_text)])
        return ParentNode("pre", [code_node])
    elif block_type == BlockType.QUOTE:
        lines = block.split("\n")
        normalized_lines = []
        for line in lines:
            normalized_line = ""
            if line.startswith("> "):
                normalized_line = line[2:]
            elif line.startswith(">"):
                normalized_line = line[1:]
            else:
                normalized_line = line
            normalized_lines.append(normalized_line)
        quote_text = "\n".join(normalized_lines)
        return ParentNode("blockquote", text_to_children(quote_text))
    elif block_type == BlockType.UNORDERED_LIST:
        lines = block.split("\n")
        li_nodes = []
        for line in lines:
            normalized_line = line[2:]
            li_nodes.append(ParentNode("li", text_to_children(normalized_line)))
        return ParentNode("ul", li_nodes)
    elif block_type == BlockType.ORDERED_LIST:
        lines = block.split("\n")
        li_nodes = []
        for line in lines:
            normalized_line = line.split(". ", 1)[1]
            li_nodes.append(ParentNode("li", text_to_children(normalized_line)))
        return ParentNode("ol", li_nodes)

def define_heading_type(block):
    level = heading_level(block)
    text = block[level:]
    if text.startswith(" "):
        text = text[1:]
    children = text_to_children(text)
    if level == 0:
        return ParentNode("p", text_to_children(block))
    return ParentNode(f"h{level}", children)

def text_to_children(text):
    result = []
    text_nodes = text_to_textnodes(text)
    for node in text_nodes:
        htmlnode = text_node_to_html_node(node)
        result.append(htmlnode)
    return result

def heading_level(line):
    level = 0
    for ch in line:
        if ch == "#" and level < 6:
            level += 1
        else:
            break
    return level