# Write a program to display only those lines of a file that contain a particular word.

filename = input("Enter filename: ")
word = input("Enter word to search: ")
try:
    with open(filename, "r") as file:
        for line in file:
            if word.casefold() in line.casefold(): 
                print(line, end="")
except FileNotFoundError: 
    print("File not found.")

