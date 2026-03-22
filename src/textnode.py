from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    TEXT = "text"
    BOLD = "bold" # **Bold text** is formatted like so
    ITALIC = "italic" # _Italic text_ is formatted like so
    CODE = "code" # `Code text` is formatted like so
    LINK = "link" #Links are made in this format, in this format: [anchor text](url)
    IMAGE = "image" #Images, in this format: ![alt text](url)


class TextNode:
    
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        return self.text == other.text and self.text_type == other.text_type and self.url == other.url

    def __repr__(self):
        text_type_value = self.text_type.value
        return f"TextNode({self.text}, {text_type_value}, {self.url})"

def text_node_to_html_node(text_node):

    #Remember that you're turning TextNode INTO a LeafNode, not the other way around.
    # TextNode(text) becomes LeafNode.value
    # TextNode(Text_type) becomes LeafNode.tag
    # TextNode(url) becomes LeafNode.props as a dictionary.

    if text_node.text_type == TextType.TEXT:
        return LeafNode(None,text_node.text)
    elif text_node.text_type == TextType.BOLD:
        return LeafNode("b", text_node.text)
    elif text_node.text_type == TextType.ITALIC:
        return LeafNode("i", text_node.text)
    elif text_node.text_type == TextType.CODE:
        return LeafNode("code", text_node.text)
    elif text_node.text_type == TextType.LINK:
        return LeafNode("a", text_node.text, {"href": text_node.url})
    elif text_node.text_type == TextType.IMAGE:
        return LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
    else:
        raise Exception("Invalid Text Type")