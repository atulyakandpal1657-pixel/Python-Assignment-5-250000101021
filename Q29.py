# Write a program to read a file from a specified file pointer position.

filename = input("Enter filename: ")
position = int(input("Enter character position: "))
try:
    with open(filename, "r") as file:
        file.seek(position)
        print(file.read())
except (OSError, ValueError) as error: 
    print("Error:", error)

