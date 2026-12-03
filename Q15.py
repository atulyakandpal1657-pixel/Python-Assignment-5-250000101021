# Write a program to append additional text to an existing file.

filename = input("Enter existing filename: ")
text = input("Enter text to append: ")
try:
    with open(filename, "a") as file:
        file.write("\n" + text)
    print("Text appended.")
except OSError as error: 
    print("File error:", error)

