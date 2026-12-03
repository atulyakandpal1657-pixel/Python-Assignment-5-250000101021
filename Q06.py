# Write a program to count the total number of characters in a text file.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file:
        print("Characters =", len(file.read()))
except FileNotFoundError: 
    print("File not found.")

