# Write a program to rename an existing file using the os module.

import os
old = input("Enter existing filename: ")
new = input("Enter new filename: ")
if os.path.isfile(old) and not os.path.exists(new):
    os.rename(old, new)
    print("File renamed.")
else: 
    print("Source missing or destination already exists.")

