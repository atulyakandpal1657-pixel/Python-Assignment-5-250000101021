# Write a program to delete an existing file using the os module.

import os
path = input("Enter file to delete: ")
confirm = input(f"Type DELETE to permanently delete {path}: ")
if confirm == "DELETE" and os.path.isfile(path):
    os.remove(path)
    print("File deleted.")
else: 
    print("Deletion cancelled or path is not a file.")

