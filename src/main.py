import sys
import textnode
import os
from copy_content import copy_contents
from generate_page import generate_page, generate_pages_recursive

def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    copy_contents("static", "public")
    generate_pages_recursive("content", "template.html", "public", basepath)

if __name__ == "__main__":
    main()