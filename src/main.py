import os
import shutil

def copy_static_to_public():
    path_to_public = "./public"
    path_to_source = "./static"
    # Removing ./public
    if os.path.exists(path_to_public): 
        shutil.rmtree(path_to_public) 
    #Copying from ./static to ./public
    copying(path_to_source, path_to_public)

def copying(path_to_source, path_to_public):
    # Creating a public folder if it doesn't exist
    if not os.path.exists(path_to_public):
        os.mkdir(path_to_public)
    # Checking if the source folder exists
    if not os.path.exists(path_to_source):
        raise ValueError("Source directory doesn't exist")
    content = os.listdir(path_to_source)
    if len(content) != 0:
        for item in content:
            new_path = os.path.join(path_to_source, item)
            dest_path = os.path.join(path_to_public, item)
            if os.path.isfile(new_path):
                print(f"Copying: {new_path} > {dest_path}")
                shutil.copy(new_path, dest_path)
            else:
                print(f"Copying: {new_path} > {dest_path}")
                copying(new_path, dest_path)
                
    


def main():
    #node = TextNode("This is some anchor text", Inline.LINK, "https://www.boot.dev")
    #print(node)
    copy_static_to_public()

main()
