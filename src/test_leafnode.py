import unittest
from leafnode import LeafNode


class TestLeafNode(unittest.TestCase):
    def test_eq_tag_and_value(self):
        node = LeafNode("a","b")
        node2 = LeafNode("a","b")
        self.assertEqual(node, node2)

    def test_eq_props(self):
        node = LeafNode("a","b",props={ "url":"blob"})
        node2 = LeafNode("a","b",props={ "url":"blob"})
        self.assertEqual(node, node2)

    def test_neq_tag(self):
        node = LeafNode("b","c")
        node2 = LeafNode("a","c")
        self.assertNotEqual(node, node2)

    def test_neq_value(self):
        node = LeafNode("c","b")
        node2 = LeafNode("c","a")
        self.assertNotEqual(node, node2)

    def test_neq_props_empty(self):
        node = LeafNode("a","b",{ "url":"blob"})
        node2 = LeafNode("a","b", {})
        self.assertNotEqual(node, node2)

    def test_neq_props_key(self):
        node = LeafNode("a","b",{ "url":"blob"})
        node2 = LeafNode("a","b",{ "style":"blob"})
        self.assertNotEqual(node, node2)

    def test_eq_props_value(self):
        node = LeafNode("a","b",{ "url":"blob"})
        node2 = LeafNode("a","b",{ "url":"plip"})
        self.assertNotEqual(node, node2)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click Me!", { "href":"https://www.moonforge.com"})
        html = node.to_html()
        # print(f"HTML: {html}")
        self.assertEqual(html,"<a href=\"https://www.moonforge.com\">Click Me!</a>")

    def test_leaf_no_value(self):
        try:
            node = LeafNode("p",None)
        except ValueException as ve:
            self.assertEqual(ve, "all leaf nodes must have a value")

if __name__ == "__main__":
    unittest.main()


