import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode

#You have tag, value, children, props as options for your nodes

class TestHTMLNode(unittest.TestCase):
    def test_eq_html_nodes(self):
        node1dictionary = {
            "test": "value",
            "test 2": "value2",
        }

        node2dictionary = {
            "test": "value",
            "test 2": "value2"
        }

        node = HTMLNode("tag here", "value here", "children here", node1dictionary)
        node2 = HTMLNode("tag here", "value here", "children here", node2dictionary)
        node_test = node.props_to_html()
        node2_test = node2.props_to_html()
        self.assertEqual(node_test, node2_test)

        #To test if filled values for all items works as intended

    def test_eq_html_nodes_no_arguments(self):
        node = HTMLNode()
        node2 = HTMLNode()
        node_test = node.props_to_html()
        node2_test = node2.props_to_html()
        self.assertEqual(node_test, node2_test)

        #To test if default arguments=None for both nodes still returns equal nodes

    def test_eq_html_nodes_different_dictionary_values(self):
        node1dictionary = {
            "test": "value",
            "test 2": "value2",
        }

        node2dictionary = {
            "test": "value",
            "test 2": "different_value"
        }

        node = HTMLNode("tag here", "value here", "children here", node1dictionary)
        node2 = HTMLNode("tag here", "value here", "children here", node2dictionary)
        node_test = node.props_to_html()
        node2_test = node2.props_to_html()
        self.assertNotEqual(node_test, node2_test)

        #To test if different values of dictionaries works as intended

    def test_no_dictionary_only_value_difference(self):

        node1dictionary = {
            "test": "value",
            "test 2": "value2",
        }

        node = HTMLNode("","","",node1dictionary)
        node2 = HTMLNode()
        node_test = node.props_to_html()
        node2_test = node2.props_to_html()
        self.assertNotEqual(node_test, node2_test)

    def test_props_to_html_exact_output(self):
        node = HTMLNode(props={"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com" target="_blank"')

    def test_to_html_raises(self):
        node = HTMLNode()
        self.assertRaises(NotImplementedError, node.to_html)


    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    #Tests if argument passed through to LeafNode equals exact expected outcome of literal string.

    def test_leaf_node_error(self):
        node = LeafNode("tag",None)
        self.assertRaises(ValueError, node.to_html)

    #Tests if a missing value in the LeafNode brings up expected ValueError.

    def test_different_tag_type(self):
        node = LeafNode("a", "Value goes here", props={"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com" target="_blank">Value goes here</a>')

    #Tests another argument passed to LeafNode equals exact expected outcome of literal string.

    def test_leaf_no_tag_type(self):
        node = LeafNode(None, "Value goes here")
        self.assertEqual(node.to_html(), "Value goes here")


    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

if __name__ == "__main__":
    unittest.main()