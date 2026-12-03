# Write a program to read all lines of a file using the readlines() function.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file:
        lines = file.readlines()
    for line in lines: 
        print(line, end="")
except FileNotFoundError: 
    print("File not found.")

