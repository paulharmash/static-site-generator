import os
import shutil
import sys

from page_generation import generate_pages_recursive

def copy_static_to_public():
    path_to_docs = "./docs"
    path_to_source = "./static"
    # Removing ./doc
    if os.path.exists(path_to_docs): 
        shutil.rmtree(path_to_docs) 
    #Copying from ./static to ./doc
    copying(path_to_source, path_to_docs)

def copying(path_to_source, path_to_docs):
    # Creating a doc folder if it doesn't exist
    if not os.path.exists(path_to_docs):
        os.mkdir(path_to_docs)
    # Checking if the source folder exists
    if not os.path.exists(path_to_source):
        raise ValueError("Source directory doesn't exist")
    content = os.listdir(path_to_source)
    if len(content) != 0:
        for item in content:
            new_path = os.path.join(path_to_source, item)
            dest_path = os.path.join(path_to_docs, item)
            if os.path.isfile(new_path):
                print(f"Copying: {new_path} > {dest_path}")
                shutil.copy(new_path, dest_path)
            else:
                print(f"Copying: {new_path} > {dest_path}")
                copying(new_path, dest_path)

def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    copy_static_to_public()
    generate_pages_recursive("content", "template.html", "docs", basepath)

main()
