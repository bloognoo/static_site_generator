import unittest
from textnode import TextNode, TextType
from split_nodes import split_nodes_delimiter

class TestTextNode(unittest.TestCase):
    def test_eq_text(self):
        node = TextNode("This is text with a ###text block### word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "###", TextType.TEXT)
        self.assertEqual(new_nodes,[ TextNode("This is text with a ###text block### word",TextType.TEXT), ])

    def test_eq_bold(self):
        node = TextNode("This is text with a `bold block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.BOLD)
        self.assertEqual(new_nodes,[ TextNode("This is text with a ", TextType.TEXT), TextNode("bold block", TextType.BOLD), TextNode(" word", TextType.TEXT), ])

    def test_eq_italic(self):
        node = TextNode("This is text with a `italic block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.ITALIC)
        self.assertEqual(new_nodes,[ TextNode("This is text with a ", TextType.TEXT), TextNode("italic block", TextType.ITALIC), TextNode(" word", TextType.TEXT), ])

    def test_eq_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(new_nodes,[ TextNode("This is text with a ", TextType.TEXT), TextNode("code block", TextType.CODE), TextNode(" word", TextType.TEXT), ])

    def test_eq_link(self):
        node = TextNode("This is text with a `link block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.LINK)
        self.assertEqual(new_nodes,[ TextNode("This is text with a ", TextType.TEXT), TextNode("link block", TextType.LINK), TextNode(" word", TextType.TEXT), ])

    def test_eq_image(self):
        node = TextNode("This is text with a `image block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.IMAGE)
        self.assertEqual(new_nodes,[ TextNode("This is text with a ", TextType.TEXT), TextNode("image block", TextType.IMAGE), TextNode(" word", TextType.TEXT), ])

if __name__ == "__main__":
    unittest.main()

