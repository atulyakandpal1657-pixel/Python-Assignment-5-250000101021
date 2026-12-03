# Write a program to read a file and display only those lines that start with a particular character.

filename = input("Enter filename: ")
ch = input("Enter starting character: ")
try:
    with open(filename, "r") as file:
        for line in file:
            if line.startswith(ch): 
                print(line, end="")
except FileNotFoundError: 
    print("File not found.")

