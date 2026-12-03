# Write a program to check whether a specified path represents a file or directory.

import os
path = input("Enter path: ")
if os.path.isfile(path): 
    print("Path represents a file.")
elif os.path.isdir(path): 
    print("Path represents a directory.")
else: 
    print("Path does not exist or is another type.")

