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