import os
from enum import Enum
from htmlnode import *
from textnode import *
from markdown_blocks import *

def extract_title(markdown):
    blocks = markdown.split("\n")
    for line in blocks:
        if line.startswith("# "):
            return line[2:]
    raise Exception("No h1 header")

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    from_file = open(from_path, "r")
    from_path_contents = from_file.read()
    from_file.close()
    from_template = open(template_path, "r")
    from_template_contents = from_template.read()
    from_template.close()
    node = markdown_to_html_node(from_path_contents)
    html = node.to_html()
    title = extract_title(from_path_contents)
    from_template_contents = from_template_contents.replace("{{ Title }}", title)
    from_template_contents = from_template_contents.replace("{{ Content }}", html)
    
    dest_dir_path = os.path.dirname(dest_path)
    if dest_dir_path != "":
        os.makedirs(dest_dir_path, exist_ok=True)

    to_file = open(dest_path, "w") 
    to_file.write(from_template_contents)
    to_file.close()
