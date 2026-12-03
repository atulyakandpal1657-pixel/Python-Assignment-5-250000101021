# Write a program to find the longest word in a text file.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file:
        words = file.read().split()
    if words: 
        print("Longest word =", max(words, key=len))
    else: 
        print("File is empty.")
except FileNotFoundError: 
    print("File not found.")

