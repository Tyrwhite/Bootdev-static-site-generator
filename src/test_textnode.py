import unittest

from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import *


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq_TextType(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_text_eq_url(self):
        node = TextNode("placeholder", TextType.TEXT, "www.wikipedia.org")
        node2 = TextNode("placeholder", TextType.TEXT, "www.wikipedia.org")
        self.assertEqual(node, node2)

    def test_same_text_and_type_unequal_url(self):
        node = TextNode("placeholder", TextType.TEXT, "www.google.com")
        node2 = TextNode("placeholder", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_same_text_and_url_different_type(self):
        node = TextNode("placeholder", TextType.BOLD, "www.google.com")
        node2 = TextNode("placeholder", TextType.ITALIC, "www.google.com")
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

if __name__ == "__main__":
    unittest.main()