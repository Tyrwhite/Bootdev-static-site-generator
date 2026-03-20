from enum import Enum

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