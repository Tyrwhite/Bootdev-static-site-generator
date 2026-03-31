import re
from textnode import TextNode, TextType, text_node_to_html_node

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            split_nodes = []
            section = node.text.split(delimiter)
            if len(section) % 2 == 0:
                raise Exception("Unclosed delimiter")
            for i in range(len(section)):
                if section[i] == "":
                    pass
                elif i % 2 == 0:
                    split_nodes.append(TextNode(section[i], TextType.TEXT))
                else:
                    split_nodes.append(TextNode(section[i], text_type))
            new_nodes.extend(split_nodes)
    return new_nodes

def extract_markdown_images(text):
    matches = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    return matches

    # This is made up of outside pieces ! + \[ (.*?) \]  and then  \( (.*?) \)
    # The opening backslash has a closing backslash, and then the second has an opening backslash and closing backslash.


def extract_markdown_links(text):
    matches = re.findall(r"\[(.*?)\]\((.*?)\)",text)
    return matches

def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        original_text = node.text
        split_node_text = extract_markdown_images(original_text)
        if len(split_node_text) == 0:
            new_nodes.append(node)
            continue
        else:
            for image in split_node_text:
                sections = original_text.split(f"![{image[0]}]({image[1]})", 1)
                if sections[0] != "":
                    new_nodes.append(TextNode(sections[0], TextType.TEXT))
                new_nodes.append(TextNode(image[0], TextType.IMAGE, image[1]))  # the image
                original_text = sections[1]
            if original_text != "":
                    new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes



def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        original_text = node.text
        split_node_text = extract_markdown_links(original_text)
        if len(split_node_text) == 0:
            new_nodes.append(node)
            continue
        else:
            for link in split_node_text:
                sections = original_text.split(f"[{link[0]}]({link[1]})", 1)
                if sections[0] != "":
                    new_nodes.append(TextNode(sections[0], TextType.TEXT))
                new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))  # the image
                original_text = sections[1]
            if original_text != "":
                    new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes



#class TextType(Enum):
 #   TEXT = "text"
  #  BOLD = "bold" # **Bold text** is formatted like so
   # ITALIC = "italic" # _Italic text_ is formatted like so
    #CODE = "code" # `Code text` is formatted like so
    #LINK = "link" #Links are made in this format, in this format: [anchor text](url)
    #IMAGE = "image" #Images, in this format: ![alt text](url)


