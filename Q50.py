# Write a program to create a text file, write data into it, read its contents, close it and finally delete it.

import os
filename = "temporary_assignment_demo.txt"
try:
    with open(filename, "w") as file:
        file.write("Temporary demonstration data.")
    file = open(filename, "r")
    print(file.read())
    file.close()
    print("Closed:", file.closed)
    if os.path.isfile(filename):
        os.remove(filename)
        print("Temporary file deleted.")
except OSError as error: 
    print("File error:", error)

