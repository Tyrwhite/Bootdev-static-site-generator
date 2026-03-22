import unittest

from textnode import TextNode, TextType, text_node_to_html_node
from inline import split_nodes_delimiter

#You have tag, value, children, props as options for your nodes


class TestSplitNotesDelimiter(unittest.TestCase):
    def test_split_nodes_delimiter_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ]
        )

if __name__ == "__main__":
    unittest.main()