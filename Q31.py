# Write a program to count the number of vowels in a text file.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file: 
        text = file.read()
    for ch in text:
        if ch.lower() in 'aeiou':
            vowels += 1
except FileNotFoundError: 
    print("File not found.")

