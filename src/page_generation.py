import os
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
    

 