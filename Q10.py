# Write a program to display the contents of a file in reverse order of lines.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file:
        for line in reversed(file.readlines()): 
            print(line, end="")
except FileNotFoundError: 
    print("File not found.")

