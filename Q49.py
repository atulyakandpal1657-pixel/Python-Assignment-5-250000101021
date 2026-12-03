# Write a program to rename a text file and then display its contents.

import os
old = input("Enter existing text filename: ")
new = input("Enter new filename: ")
if os.path.isfile(old) and not os.path.exists(new):
    os.rename(old, new)
    with open(new, "r") as file: 
        print(file.read())
else: 
    print("Source missing or destination already exists.")

