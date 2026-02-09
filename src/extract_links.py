import re
from textnode import TextNode, TextType

def extract_markdown_images(text):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def split_nodes_image(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type == TextType.IMAGE:
            new_nodes.append(old_node)
            continue
        else:
            parts = re.split(r"(!\[.*?\]\(.*?\))", old_node.text)
            if len(parts) == 1:
                new_nodes.append(old_node)
                continue
            for part in parts:
                if len(part) == 0:
                    continue
                if part.startswith("!["):
                    extracted = extract_markdown_images(part)
                    new_nodes.append(TextNode(extracted[0][0], TextType.IMAGE, extracted[0][1]))  
                else:
                    new_nodes.append(TextNode(part, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type == TextType.LINK:
            new_nodes.append(old_node)
            continue
        else:
            parts = re.split(r"(\[.*?\]\(.*?\))", old_node.text)
            if len(parts) == 1:
                new_nodes.append(old_node)
                continue
            for part in parts:
                if len(part) == 0:
                    continue
                if part.startswith("["):
                    extracted = extract_markdown_links(part)
                    new_nodes.append(TextNode(extracted[0][0], TextType.LINK, extracted[0][1]))  
                else:
                    new_nodes.append(TextNode(part, TextType.TEXT))
    return new_nodes

"""
def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        if delimiter not in old_node.text:
            new_nodes.append(old_node)
        else:
            parts = old_node.text.split(delimiter)
            if len(parts) % 2 == 0:
                raise ValueError("Invalid Markdown syntax")
            for i, part in enumerate(parts):
                if i % 2 == 0:
                    if part != "":
                        new_nodes.append(TextNode(part, TextType.TEXT))
                else:
                    new_nodes.append(TextNode(part, text_type))

    return new_nodes
"""