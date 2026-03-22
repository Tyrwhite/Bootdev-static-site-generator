class HTMLNode:

    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag  #A string representing the HTML tag name, like "p", "a", "h1", etc.
        self.value = value #A string representing the value of of the HTML tag, e.g. the text inside a paragraph
        self.children = children #A list of HTML objects representing children of this Node
        self.props = props #A dictionary of key-value pairs representing the attributes of this HTML tag. 
                           #For example, a link (<a> tag) might have {"href": "https://google.com"}

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if self.props is None or len(self.props) == 0:
            return ""
        string = ""
        for key in self.props:
            string = string + ' ' + key + '="' + self.props[key] + '"'
        return string

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode):

    def __init__(self,tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError("All leaf nodes should have a value")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):

    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("All parent nodes must have a tag")
        if self.children is None:
            raise ValueError("All parent nodes must have a child assigned, otherwise it's not a parent node")
        children_html = ""
        for child in self.children:
            children_html = children_html + child.to_html()

        return f"<{self.tag}>{children_html}</{self.tag}>"