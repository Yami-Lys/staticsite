import textnode
import os
import shutil
from copy_content import copy_contents
from generate_page import generate_page, generate_pages_recursive


    


def main():
    copy_contents("static", "public")
    #generate_page("content/index.md", "template.html", "public/index.html")
    generate_pages_recursive("content", "template.html", "public")
    node = textnode.TextNode("Hello, World!", textnode.TextNodeType.Plain, "https://example.com")
    print(node)
if __name__ == "__main__":    main()