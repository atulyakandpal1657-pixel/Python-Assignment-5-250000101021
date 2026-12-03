# Write a program to count the total number of words in a text file.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file:
        print("Words =", len(file.read().split()))
except FileNotFoundError: 
    print("File not found.")

