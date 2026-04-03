from enum import Enum
from htmlnode import HTMLNode, LeafNode, ParentNode

class TextNodeType(Enum):
    Plain = "plain"
    Bold = "bold"
    Italic = "italic"
    Code = "code"
    Link = "link"
    Image = "image"

class TextNode:
    def __init__(self, text, type, url=None):
        self.text = text
        self.type = type
        self.url = url
    def __eq__(self, other):
        return self.text == other.text and self.type == other.type and self.url == other.url
    def __repr__(self):
        return f"TextNode({self.text}, {self.type}, {self.url})"
        
def text_node_to_html_node(self):
        if self.type == TextNodeType.Plain:
            return LeafNode(None, self.text)
        elif self.type == TextNodeType.Bold:
            return LeafNode("b", self.text)
        elif self.type == TextNodeType.Italic:
            return LeafNode("i", self.text)
        elif self.type == TextNodeType.Code:
            return LeafNode("code", self.text)
        elif self.type == TextNodeType.Link:
            return LeafNode("a", self.text, {"href": self.url})
        elif self.type == TextNodeType.Image:
            return LeafNode("img", None, {"src": self.url, "alt": self.text})
        else:
            raise ValueError(f"Unknown TextNodeType: {self.type}")
            