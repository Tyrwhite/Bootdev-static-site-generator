from enum import Enum
from htmlnode import *
from textnode import *
from inline import text_to_textnodes

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading" # **Bold text** is formatted like so
    CODE = "code" # _Italic text_ is formatted like so
    QUOTE = "quote" # `Code text` is formatted like so
    UNORDERED_LIST = "unordered_list" #Links are made in this format, in this format: [anchor text](url)
    ORDERED_LIST = "ordered_list" #Images, in this format: ![alt text](url)


def block_to_block_type(block):
    split_block = block.split("\n")
    if split_block[0].startswith(("# ", "## ","### ","#### ","##### ","###### ")):
            return BlockType.HEADING
    if len(split_block) > 0 and split_block[0].startswith("```") and split_block[-1].endswith("```"):
            return BlockType.CODE
    if split_block[0].startswith(">"):
        for line in split_block:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if split_block[0].startswith("- "):
        for line in split_block:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    counter = 1
    if split_block[0].startswith(f"{counter}. "):
        for line in split_block:
            if not line.startswith(f"{counter}. "):
                return BlockType.PARAGRAPH
            counter += 1
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    final_list = []
    for i in range(len(blocks)):
        blocks[i] = blocks[i].strip()
        if blocks[i] != "":
            final_list.append(blocks[i])
    return final_list

def header_count(block):
    if block.startswith("# "):
        return "h1"
    elif block.startswith("## "):
        return "h2"
    elif block.startswith("### "):
        return "h3"
    elif block.startswith("#### "):
        return "h4"
    elif block.startswith("##### "):
        return "h5"
    elif block.startswith("###### "):
        return "h6"
    raise Exception("Not a header block")

def text_to_children(text):
    converted_textnode = text_to_textnodes(text)
    html_nodes = []
    for node in converted_textnode:
        html_nodes.append(text_node_to_html_node(node))
    return html_nodes


def markdown_to_html_node(markdown):
    created_nodes = []
    markdown_blocks = markdown_to_blocks(markdown)
    for block in markdown_blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            number = int(header_count(block)[1])
            stripped_text = block[number+1:]
            children = text_to_children(stripped_text)
            created_nodes.append(ParentNode(header_count(block), children))
            #
        elif block_type == BlockType.CODE:
            stripped_text = block[4:-3]
            raw_url_text = TextNode(stripped_text, TextType.TEXT)
            converted_HTML_node = text_node_to_html_node(raw_url_text)
            inner_HTML_node = ParentNode("code",[converted_HTML_node])
            outer_HTML_node = ParentNode("pre", [inner_HTML_node])
            created_nodes.append(outer_HTML_node)
            #
        elif block_type == BlockType.PARAGRAPH:
            lines = block.split("\n")
            text_string = " ".join(lines)
            children = text_to_children(text_string)
            created_nodes.append(ParentNode("p", children))
            #
        elif block_type == BlockType.QUOTE:
            lines = block.split("\n")
            stripped_lines = []
            for line in lines:
                stripped_line = line[2:]
                stripped_lines.append(stripped_line)
            text_string = " ".join(stripped_lines)
            children = text_to_children(text_string)
            created_nodes.append(ParentNode("blockquote", children))

        elif block_type == BlockType.UNORDERED_LIST:
            lines = block.split("\n")
            list_nodes = []
            for line in lines:
                stripped_line = line[2:]
                child = text_to_children(stripped_line)
                list_nodes.append(ParentNode("li", child))

            created_nodes.append(ParentNode("ul", list_nodes))
            #
        elif block_type == BlockType.ORDERED_LIST:
            lines = block.split("\n")
            list_nodes = []
            for line in lines:
                stripped_line = line.split(". ",1)[1]
                child = text_to_children(stripped_line)
                list_nodes.append(ParentNode("li", child))
            
            created_nodes.append(ParentNode("ol", list_nodes))
    return ParentNode("div", created_nodes)
    
