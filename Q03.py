# Write a program to read only the first 10 characters from a file.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file:
        print(file.read(10))
except FileNotFoundError: 
    print("File not found.")

