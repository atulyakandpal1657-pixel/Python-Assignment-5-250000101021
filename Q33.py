# Write a program to count the number of digits and special characters in a text file.

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file: 
        text = file.read()
    for ch in text:
        if ch.isdigit():
            digits += 1
        elif not ch.isalnum() and not ch.isspace():
            special += 1
    print("Digits =", digits, "Special characters =", special)
except FileNotFoundError: 
    print("File not found.")

