# Write a program to count the occurrences of a particular word in a text file.

filename = input("Enter filename: ")
word = input("Enter word: ")
try:
    with open(filename, "r") as file: 
        text = file.read()
    words = []
    for w in text.split():
        if w.casefold() == word.casefold():
            words.append(w)
    print("Occurrences =", len(words))
except FileNotFoundError: 
    print("File not found.")

