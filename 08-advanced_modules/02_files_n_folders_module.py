import os

# List directory
workdir = os.getcwd()
print(workdir)
workdir_items = os.listdir()
print(workdir_items)
workdir_items = os.listdir(workdir)
print(workdir_items)

# Create file
file_name = "move_me.txt"
file_abs_path = workdir + "\\" + file_name
f = open(file_abs_path, "w+")
f.write("Batur system is active.")
f.close()
print(f"File created: {os.listdir(workdir)}")

# Moving file to 
import shutil

module_dir = workdir + "\\08-advanced_modules"
if os.path.isfile(module_dir+"\\"+file_name) == True:
    os.remove(module_dir+"\\"+file_name)
shutil.move(file_abs_path, module_dir)
print(f"File moved: {os.listdir(module_dir)}")

for folder, sub_folders, files in os.walk(workdir+"\\04-modules_subpackage"):
    print(f"Folder: {folder}")
    for sub_folder in sub_folders:
        print(f"\t- Subfolder: {sub_folder}")
    for file in files:
        print(f"\t* File: {file}")
    print("----")