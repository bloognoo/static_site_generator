import unittest
from textnode import TextNode, TextType
from split_nodes import split_nodes_delimiter, split_nodes_image, split_nodes_link

class TestSplitNodes(unittest.TestCase):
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

    def test_split_node_link(self):
        node = TextNode( "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT,)
        new_nodes = split_nodes_link([node])
        expected = [ TextNode("This is text with a link ", TextType.TEXT), TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"), TextNode(" and ", TextType.TEXT), TextNode( "to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"), ]
        self.assertEqual(new_nodes,expected)

    def test_split_node_link_not_image(self):
        node = TextNode( "This is text with a link [to boot dev](https://www.boot.dev) and an image ![to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT,)
        new_nodes = split_nodes_link([node])
        expected = [ TextNode("This is text with a link ", TextType.TEXT), TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"), TextNode(" and an image ![to youtube](https://www.youtube.com/@bootdotdev)"), ]
        self.assertEqual(new_nodes,expected)

    def test_split_node_link_no_link(self):
        node = TextNode( "This is text with no link and an image ![to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT,)
        new_nodes = split_nodes_link([node])
        expected = [ TextNode("This is text with no link and an image ![to youtube](https://www.youtube.com/@bootdotdev)"), ]
        self.assertEqual(new_nodes,expected)

    def test_split_node_image(self):
        node = TextNode( "This is text with a link ![to boot dev](https://www.boot.dev) and ![to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT,)
        new_nodes = split_nodes_link([node])
        expected = [ TextNode("This is text with a link ", TextType.TEXT), TextNode("to boot dev", TextType.IMAGE, "https://www.boot.dev"), TextNode(" and ", TextType.TEXT), TextNode( "to youtube", TextType.IMAGE, "https://www.youtube.com/@bootdotdev"), ]
        self.assertEqual(new_nodes,expected)

    def test_split_node_image_not_link(self):
        node = TextNode( "This is text with a link [to boot dev](https://www.boot.dev) and an image ![to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT,)
        new_nodes = split_nodes_link([node])
        expected = [ TextNode("This is text with a link [to boot dev](https://www.boot.dev) and ", TextType.TEXT), TextNode( "to youtube", TextType.IMAGE, "https://www.youtube.com/@bootdotdev"), ]
        self.assertEqual(new_nodes,expected)

    def test_split_node_image_no_image(self):
        node = TextNode( "This is text with no link and an image [to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT,)
        new_nodes = split_nodes_link([node])
        expected = [ TextNode("This is text with no link and an image [to youtube](https://www.youtube.com/@bootdotdev)"), ]
        self.assertEqual(new_nodes,expected)

    def test_split_node_image_then_link(self):
        node = TextNode( "This is text with a link ![to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT,)
        new_nodes = split_nodes_image(split_nodes_link([node]))
        expected = [ TextNode("This is text with a link ", TextType.TEXT), TextNode("to boot dev", TextType.IMAGE, "https://www.boot.dev"), TextNode(" and ", TextType.TEXT), TextNode( "to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"), ]
        self.assertEqual(new_nodes,expected)

    def test_split_node_link_then_image(self):
        node = TextNode( "This is text with a link [to boot dev](https://www.boot.dev) and ![to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT,)
        new_nodes = split_nodes_image(split_nodes_link([node]))
        expected = [ TextNode("This is text with a link ", TextType.TEXT), TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"), TextNode(" and ", TextType.TEXT), TextNode( "to youtube", TextType.IMAGE, "https://www.youtube.com/@bootdotdev"), ]
        self.assertEqual(new_nodes,expected)
if __name__ == "__main__":
    unittest.main()

