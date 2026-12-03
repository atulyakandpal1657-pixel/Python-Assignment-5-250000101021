# Write a program to display all filenames present in a specified directory.

import os
directory = input("Enter directory path (blank for current directory): ") or "."
if os.path.isdir(directory):
    for name in os.listdir(directory): 
        print(name)
else: 
    print("Directory does not exist.")

