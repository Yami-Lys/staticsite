import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode("div", "Hello, world!")
        node2 = HTMLNode("div", "Hello, world!")
        self.assertEqual(node, node2)
        node3 = HTMLNode("span", "Hello, world!")
        self.assertNotEqual(node, node3)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
        node2 = LeafNode(None, "Hello, world!")
        self.assertEqual(node2.to_html(), "Hello, world!")
        node3 = LeafNode("p", "Hello, world!", {"class": "text"})
        self.assertEqual(node3.to_html(), '<p class="text">Hello, world!</p>')
        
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
        child_node2 = LeafNode("span", "child2")
        parent_node2 = ParentNode("div", [child_node, child_node2])
        self.assertEqual(     parent_node2.to_html(),
            "<div><span><b>grandchild</b></span><span>child2</span></div>",
        )

if __name__ == "__main__":
    unittest.main()