import re
from textnode import TextNode, TextType
from split_delimiter import split_nodes_delimiter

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

def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]

    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)

    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)

    return nodes