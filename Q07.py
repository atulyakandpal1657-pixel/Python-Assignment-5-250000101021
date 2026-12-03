# Write a program to count the total number of lines in a text file.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file:
        print("Lines =", len(file.readlines()))
except FileNotFoundError: 
    print("File not found.")

