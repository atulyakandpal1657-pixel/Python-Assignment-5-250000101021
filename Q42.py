# Write a program to display the name and other available information of a file using appropriate file-related functions.

import os
path = input("Enter file path: ")
if os.path.exists(path):
    print("Name:", os.path.basename(path))
    print("Absolute path:", os.path.abspath(path))
    print("Size in bytes:", os.path.getsize(path))
else: 
    print("Path does not exist.")

