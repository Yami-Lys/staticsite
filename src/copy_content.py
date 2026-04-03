import os
import shutil
 
 
def copy_contents(src, dst):
    # Delete destination directory if it exists, for a clean copy
    if os.path.exists(dst):
        print(f"Deleting contents of destination directory: {dst}")
        shutil.rmtree(dst)
 
    # Recreate the destination directory
    os.mkdir(dst)
    print(f"Created directory: {dst}")
 
    # Iterate over everything in the source directory
    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)
 
        if os.path.isfile(src_path):
            # Base case: it's a file, copy it
            shutil.copy(src_path, dst_path)
            print(f"Copied file: {src_path} -> {dst_path}")
        else:
            # Recursive case: it's a subdirectory, recurse into it
            print(f"Entering subdirectory: {src_path}")
            copy_contents(src_path, dst_path)
 
 
if __name__ == "__main__":
    copy_contents("static", "public")