subdir = "08-advanced_modules/"

f = open(subdir+'data_1.txt', 'w+')
f.write("Top Secret CYCLONE source data.")
f.close()

f = open(subdir+'data_2.txt', 'w+')
f.write("ARMATA Cyrix Quantum processor.")
f.close()

### Zipping Files ###
import zipfile

comp_file = zipfile.ZipFile(subdir+'comp_file.zip','w')
comp_file.write(subdir+'data_1.txt',compress_type=zipfile.ZIP_DEFLATED)
comp_file.write(subdir+'data_2.txt',compress_type=zipfile.ZIP_DEFLATED)
comp_file.close()

### Unzip Files ###
zip_obj = zipfile.ZipFile(subdir+'comp_file.zip','r')
zip_obj.extractall(subdir+"extracted_content")

### Using shutil ###
import os
import shutil

workdir = os.getcwd()
print(workdir)
directory_to_zip = workdir + '\\08-advanced_modules'

# Creating a zip archive
output_filename = '08-advanced_modules/advanced_modules'
# Just fill in the output_filename and the directory to zip
# Note this won't run as is because the variable are undefined
shutil.make_archive(output_filename,'zip',directory_to_zip)
# Extracting a zip archive
dir_for_extract_result = workdir + '\\08-advanced_modules\\extract_shutil'
# Notice how the parameter/argument order is slightly different here
shutil.unpack_archive(output_filename+".zip",dir_for_extract_result,'zip')

import sys

def search_files_by_ext(abs_path, ext=""):
    workdir_items = os.listdir(abs_path)
    ret_files = [x for x in workdir_items if ext in x]

    return ret_files

print("Cleanup (Y/N)?")
cleanup = sys.stdin.read(1).capitalize()
if (cleanup == 'Y'):
    print("Cleanup start...")
    
    workdir = os.getcwd() + '\\08-advanced_modules'
    folders_del = ["extract_shutil", "extracted_content"]
    for folder in folders_del:
        abs_path = os.path.join(workdir, folder)    
        if os.path.isdir(abs_path) == True:
            print(f'Deleting folder: {abs_path}')
            shutil.rmtree(abs_path, ignore_errors=False)

    files_del = search_files_by_ext(os.getcwd() + '\\08-advanced_modules', '.zip')
    for file in files_del:
        abs_path = os.path.join(workdir, file)    
        if os.path.isfile(abs_path) == True:
            print(f'Deleting files: {abs_path}')
            os.remove(abs_path)
    
    print("...done!")
    print("------------")
    workdir_items = os.listdir(workdir)
    for item in workdir_items:
        print(item)
else:
    print("No cleanup.")