from textnode import TextNode, TextType

def main():
    dummy_text = "placeholder"
    dummy_url = "url-here"

    node = TextNode(dummy_text, TextType.BOLD, dummy_url)
    print(node)

main()