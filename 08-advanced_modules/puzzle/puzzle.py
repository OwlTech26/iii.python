import os
import zipfile
import re

VERBOSE = False

def search_files_by_ext(abs_path, ext=""):
    workdir_items = os.listdir(abs_path)
    ret_files = [x for x in workdir_items if ext in x]

    return ret_files

def read_file(file_path):
    f = open(file_path, "r")
    ret_text = f.read()
    f.close()

    return ret_text

def unzip_archive(folder_path, archive_name):
    zip_obj = zipfile.ZipFile(os.path.join(folder_path, archive_name),'r')
    zip_obj.extractall(folder_path)

workdir = os.path.join(os.getcwd(), '08-advanced_modules\\puzzle')
archive_file_name = search_files_by_ext(workdir, ".zip")[0]
unzip_archive(workdir, archive_file_name)
archive_dir = os.path.join(workdir, "extracted_content")

instr_file = search_files_by_ext(archive_dir, ".txt")[0]
print(read_file(os.path.join(archive_dir, instr_file)))

phone_data = {}
archive_dir_items = os.listdir(archive_dir)
if instr_file in archive_dir_items: archive_dir_items.remove(instr_file)
for item in archive_dir_items:
    item_path = os.path.join(archive_dir, item)
    if VERBOSE == True:
        print(f'Seeking in: {item_path}')
    file_items = search_files_by_ext(item_path, ".txt")
    for file in file_items:
        if VERBOSE == True:
            print(f'  -> Reading: {file}')
        file_path = os.path.join(item_path, file)
        phones = re.findall(r'\d{3}-\d{3}-\d{4}', read_file(file_path))
        if phones:
            phone_data[file_path] = phones

print(phone_data)

### Cleanup ###
import sys
import shutil

print("Cleanup (Y/N)?")
cleanup = sys.stdin.read(1).capitalize()
if (cleanup == 'Y'):
    print("Cleanup start...")
    print(f'  -> Deleting folder: {archive_dir}')
    print("...done!")
    shutil.rmtree(archive_dir, ignore_errors=False)
    print("------------")
    workdir_items = os.listdir(workdir)
    for item in workdir_items:
        print(item)
else:
    print("No cleanup.")
