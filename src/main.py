from textnode import TextNode,  TextType
from htmlnode import HTMLNode
from split_nodes_delimiter import split_nodes_delimiter

def main() :
    # node = TextNode("this is some anchor text", TextType.LINK, "https://www.boot.dev")
    # print(f"{node}")

    node = TextNode("This is text with a `code block` word", TextType.TEXT)
    new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
    # print(f"O1: {new_nodes}")
    result = [ TextNode("This is text with a ", TextType.TEXT), TextNode("code block", TextType.CODE), TextNode(" word", TextType.TEXT), ]
    # print(f"O2: {result}")

main()
