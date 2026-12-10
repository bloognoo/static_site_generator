import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_eq_all_none(self):
        node = HTMLNode()
        node2 = HTMLNode(None,None,None,None)
        self.assertEqual(node, node2)

    def test_eq_tag(self):
        node = HTMLNode("a")
        node2 = HTMLNode("a")
        self.assertEqual(node, node2)

    def test_eq_value(self):
        node = HTMLNode(value="a")
        node2 = HTMLNode(value="a")
        self.assertEqual(node, node2)

    def test_eq_children(self):
        node = HTMLNode(children=[HTMLNode()])
        node2 = HTMLNode(children=[HTMLNode()])
        self.assertEqual(node, node2)

    def test_eq_props(self):
        node = HTMLNode(props={ "url":"blob"})
        node2 = HTMLNode(props={ "url":"blob"})
        self.assertEqual(node, node2)

    def test_neq_tag(self):
        node = HTMLNode("b")
        node2 = HTMLNode("a")
        self.assertNotEqual(node, node2)

    def test_neq_value(self):
        node = HTMLNode(value="b")
        node2 = HTMLNode(value="a")
        self.assertNotEqual(node, node2)

    def test_neq_children(self):
        node = HTMLNode(children=[HTMLNode()])
        node2 = HTMLNode(children=[])
        self.assertNotEqual(node, node2)

    def test_neq_props_empty(self):
        node = HTMLNode(props={ "url":"blob"})
        node2 = HTMLNode(props=dict())
        self.assertNotEqual(node, node2)

    def test_neq_props_key(self):
        node = HTMLNode(props={ "url":"blob"})
        node2 = HTMLNode(props={ "style":"blob"})
        self.assertNotEqual(node, node2)

    def test_eq_props_value(self):
        node = HTMLNode(props={ "url":"blob"})
        node2 = HTMLNode(props={ "url":"plip"})
        self.assertNotEqual(node, node2)

if __name__ == "__main__":
    unittest.main()

