import unittest
from textnode import TextNode, TextNodeType 
from textnode import text_node_to_html_node

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextNodeType.Bold)
        node2 = TextNode("This is a text node", TextNodeType.Bold)
        self.assertEqual(node, node2)
        node3 = TextNode("This is a text node", TextNodeType.Italic)
        self.assertNotEqual(node, node3)
        node4 = TextNode("This is a text node", TextNodeType.Bold, "https://example.com")
        self.assertIsNotNone(node4.url)
    def test_text(self):
        node = TextNode("This is a text node", TextNodeType.Plain)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

if __name__ == "__main__":
    unittest.main()