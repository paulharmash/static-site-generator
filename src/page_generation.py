import os

from pathlib import Path
from blocks import markdown_to_html_node

def extract_title(markdown):
    blocks = markdown.split("\n")
    for block in blocks:
        if block.startswith("# "):
            return block[2:].strip()
    raise Exception("No headings in the markdown")
        
def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        read_markdown = f.read()
    with open(template_path) as f:
        read_template = f.read()
    htmlnode = markdown_to_html_node(read_markdown).to_html()
    title = extract_title(read_markdown)
    read_template = read_template.replace("{{ Title }}", title)
    read_template = read_template.replace("{{ Content }}", htmlnode)
    
    dest_dir = os.path.dirname(dest_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(read_template)
    
def generate_pages_recursive(dir_path_content, template_path, dest_dir_path):
    files = os.listdir(dir_path_content)
    for file in files:
        path_to_file = os.path.join(dir_path_content, file)
        if os.path.isfile(path_to_file):
            dest_dir = Path(os.path.join(dest_dir_path, file)).with_suffix(".html")
            generate_page(path_to_file, template_path, dest_dir)
        else:
            dest_dir = os.path.join(dest_dir_path, file)
            generate_pages_recursive(path_to_file, template_path, dest_dir)
                
        
 

"""
os.listdir: lists the files inside the given directory
os.path.join: concatenate path segments
os.path.isfile: returns true if the given path is a file
pathlib.Path: the Path class
"""