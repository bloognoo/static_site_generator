import unittest
from parentnode import ParentNode
from leafnode import LeafNode


class TestParentNode(unittest.TestCase):
    def test_eq_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )

        html = node.to_html()
        self.assertEqual(html,"<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>")

def test_to_html_with_children(self):
    child_node = LeafNode("span", "child")
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


def test_to_html_with_grandchildren(self):
    grandchild_node = LeafNode("b", "grandchild")
    child_node = ParentNode("span", [grandchild_node])
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(
        parent_node.to_html(),
        "<div><span><b>grandchild</b></span></div>",
    )

    # def test_eq_tag_and_value(self):
    #     node = ParentNode("a","b")
    #     node2 = ParentNode("a","b")
    #     self.assertEqual(node, node2)

    # def test_eq_props(self):
    #     node = ParentNode("a","b",props={ "url":"blob"})
    #     node2 = ParentNode("a","b",props={ "url":"blob"})
    #     self.assertEqual(node, node2)

    # def test_neq_tag(self):
    #     node = ParentNode("b","c")
    #     node2 = ParentNode("a","c")
    #     self.assertNotEqual(node, node2)

    # def test_neq_value(self):
    #     node = ParentNode("c","b")
    #     node2 = ParentNode("c","a")
    #     self.assertNotEqual(node, node2)

    # def test_neq_props_empty(self):
    #     node = ParentNode("a","b",{ "url":"blob"})
    #     node2 = ParentNode("a","b", {})
    #     self.assertNotEqual(node, node2)

    # def test_neq_props_key(self):
    #     node = ParentNode("a","b",{ "url":"blob"})
    #     node2 = ParentNode("a","b",{ "style":"blob"})
    #     self.assertNotEqual(node, node2)

    # def test_eq_props_value(self):
    #     node = ParentNode("a","b",{ "url":"blob"})
    #     node2 = ParentNode("a","b",{ "url":"plip"})
    #     self.assertNotEqual(node, node2)

    # def test_leaf_to_html_p(self):
    #     node = ParentNode("p", "Hello, world!")
    #     self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    # def test_leaf_to_html_a(self):
    #     node = ParentNode("a", "Click Me!", { "href":"https://www.moonforge.com"})
    #     html = node.to_html()
    #     print(f"HTML: {html}")
    #     self.assertEqual(html,"<a href=\"https://www.moonforge.com\">Click Me!</a>")

    # def test_leaf_no_value(self):
    #     try:
    #         node = ParentNode("p",None)
    #     except ValueException as ve:
    #         self.assertEqual(ve, "all leaf nodes must have a value")

if __name__ == "__main__":
    unittest.main()



