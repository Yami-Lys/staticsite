from textnode import TextNode, TextNodeType, text_node_to_html_node
from htmlnode import ParentNode, LeafNode
from extract_image_link import extract_markdown_images, extract_markdown_links
from enum import Enum

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.type != TextNodeType.Plain:
            new_nodes.append(node)
            continue
        parts = node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise ValueError(f"Invalid Markdown syntax: no closing delimiter '{delimiter}' found in '{node.text}'")
        for i, part in enumerate(parts):
            if part == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextNodeType.Plain))
            else:
                new_nodes.append(TextNode(part, text_type))
    return new_nodes

def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.type != TextNodeType.Plain:
            new_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)
        links = extract_markdown_links(node.text)
        if not images and not links:
            new_nodes.append(node)
            continue
        text = node.text
        for alt, src in images:
            text = text.replace(f"![{alt}]({src})", "")
            new_nodes.append(TextNode(alt, TextNodeType.Image, src))
        for link_text, href in links:
            text = text.replace(f"[{link_text}]({href})", "")
            new_nodes.append(TextNode(link_text, TextNodeType.Link, href))
        if text.strip():
            new_nodes.append(TextNode(text.strip(), TextNodeType.Plain))
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.type != TextNodeType.Plain:
            new_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        if not links:
            new_nodes.append(node)
            continue
        text = node.text
        for link_text, href in links:
            text = text.replace(f"[{link_text}]({href})", "")
            new_nodes.append(TextNode(link_text, TextNodeType.Link, href))
        if text.strip():
            new_nodes.append(TextNode(text.strip(), TextNodeType.Plain))
    return new_nodes

def text_to_textnodes(text):
    nodes = [TextNode(text, TextNodeType.Plain)]
    nodes = split_nodes_delimiter(nodes, "**", TextNodeType.Bold)
    nodes = split_nodes_delimiter(nodes, "_", TextNodeType.Italic)
    nodes = split_nodes_delimiter(nodes, "`", TextNodeType.Code)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes

# markdown
    
from enum import Enum

def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    blocks = [block.strip() for block in blocks]
    blocks = [block for block in blocks if block != ""]
    return blocks

class BlockType(Enum):
    Paragraph = "paragraph"
    Heading1 = "heading1"
    Heading2 = "heading2"
    Heading3 = "heading3"
    Heading4 = "heading4"
    Heading5 = "heading5"
    Heading6 = "heading6"
    CodeBlock = "code_block"
    Quote = "quote"
    UList = "unordered_list"
    OList = "ordered_list"

def block_to_block_type(block):
    if block.startswith("```") and block.endswith("```"):
        return BlockType.CodeBlock  # was missing!
    elif block.startswith("###### "):
        return BlockType.Heading6
    elif block.startswith("##### "):
        return BlockType.Heading5
    elif block.startswith("#### "):
        return BlockType.Heading4
    elif block.startswith("### "):
        return BlockType.Heading3
    elif block.startswith("## "):
        return BlockType.Heading2
    elif block.startswith("# "):
        return BlockType.Heading1
    elif block.startswith("> "):
        return BlockType.Quote
    elif block.startswith("- "):
        return BlockType.UList
    elif block[0].isdigit() and block[1:3] == ". ":
        return BlockType.OList
    else:
        return BlockType.Paragraph

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(node) for node in text_nodes if node.text != ""]

def heading_to_html_node(block, block_type):
    level = int(block_type.value[-1])  # extracts 1-6 from "heading1" etc.
    text = block[level + 1:].strip()
    return ParentNode(f"h{level}", text_to_children(text))

def code_to_html_node(block):
    text = block[3:-3].strip()
    code_node = text_node_to_html_node(TextNode(text, TextNodeType.Code))
    return ParentNode("pre", [code_node])

def quote_to_html_node(block):
    lines = block.split("\n")
    text = "\n".join(line.lstrip(">").strip() for line in lines)
    return ParentNode("blockquote", text_to_children(text))

def unordered_list_to_html_node(block):
    items = block.split("\n")
    li_nodes = [ParentNode("li", text_to_children(item[2:].strip())) for item in items]
    return ParentNode("ul", li_nodes)

def ordered_list_to_html_node(block):
    items = block.split("\n")
    li_nodes = [ParentNode("li", text_to_children(item.split(". ", 1)[1].strip())) for item in items]
    return ParentNode("ol", li_nodes)

def paragraph_to_html_node(block):
    text = " ".join(block.split("\n"))
    return ParentNode("p", text_to_children(text))

def block_to_html_node(block):
    block_type = block_to_block_type(block)
    match block_type:
        case BlockType.Heading1 | BlockType.Heading2 | BlockType.Heading3 | BlockType.Heading4 | BlockType.Heading5 | BlockType.Heading6:
            return heading_to_html_node(block, block_type)
        case BlockType.CodeBlock:
            return code_to_html_node(block)
        case BlockType.Quote:
            return quote_to_html_node(block)
        case BlockType.UList:
            return unordered_list_to_html_node(block)
        case BlockType.OList:
            return ordered_list_to_html_node(block)
        case BlockType.Paragraph:
            return paragraph_to_html_node(block)
        case _:
            raise ValueError(f"Unknown block type: {block_type}")

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = [block_to_html_node(block) for block in blocks]
    return ParentNode("div", children)

    