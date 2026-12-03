# Write a program to check whether a specified file exists using standard file-related functions.

import os
path = input("Enter path: ")
print("File exists:", os.path.isfile(path))

