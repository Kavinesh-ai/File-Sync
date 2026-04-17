import os
import shutil

def sync_folders(src, des):
    if not os.path.exists(src):
        print("Src folder does not exist!")
        return
    if not os.path.exists(des):
        os.makedirs(des)
        print("Des folder created.")

    for file_name in os.listdir(src):
        src_path = os.path.join(src, file_name)
        dest_path = os.path.join(des, file_name)
        if os.path.isfile(src_path):
            if not os.path.exists(dest_path):
                shutil.copy2(src_path, dest_path)
                print(f"Copied: {file_name}")
            else:
                src_time = os.path.getmtime(src_path)
                dest_time = os.path.getmtime(dest_path)
                if src_time > dest_time:
                    shutil.copy2(src_path, dest_path)
                    print(f"Updated: {file_name}")

    print("Sync completed successfully!")
print("=== Folder Sync Tool ===")
src_folder = input("Enter src folder path: ")
des_folder = input("Enter des folder path: ")
sync_folders(src_folder, des_folder)
