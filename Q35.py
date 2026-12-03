# Write a program to search for a specific word in a file and display whether it exists.

filename = input("Enter filename: ")
word = input("Enter word to search: ")
try:
    with open(filename, "r") as file: 
        text = file.read()
    if word.casefold() in text.casefold():
        print("Word found.")    
except FileNotFoundError: 
    print("File not found.")

