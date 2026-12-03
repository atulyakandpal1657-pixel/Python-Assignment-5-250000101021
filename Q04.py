# Write a program to read a file line by line using the readline() function.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file:
        line = file.readline()
        while line:
            print(line, end="")
            line = file.readline()
except FileNotFoundError: 
    print("File not found.")

