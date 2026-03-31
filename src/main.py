import os
import shutil
from textnode import TextNode, TextType
from copystatic import copystatic
from gencontent import generate_page

def main():
    if os.path.exists("./public"):
        shutil.rmtree("./public")
    

    os.mkdir("./public")
    copystatic("./static", "./public")
    generate_page("./content/index.md", "./template.html", "./public/index.html")

main()