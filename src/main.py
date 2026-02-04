from textnode import TextNode
from textnode import Inline

def main():
    node = TextNode("This is some anchor text", Inline.LINK, "https://www.boot.dev")
    print(node)

main()