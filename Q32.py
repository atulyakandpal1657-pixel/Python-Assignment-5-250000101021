# Write a program to count the number of uppercase and lowercase letters in a file.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file: 
        text = file.read()
    for ch in text:
        if ch.isupper():
            uppercase += 1
        elif ch.islower():
            lowercase += 1
except FileNotFoundError: 
    print("File not found.")

