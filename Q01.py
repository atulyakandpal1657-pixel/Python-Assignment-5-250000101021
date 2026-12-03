# Write a Python program to open an existing text file in read mode and display its contents.

filename = input("Enter filename to read: ")
try:
    with open(filename, "r") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found. Create the file first.")

