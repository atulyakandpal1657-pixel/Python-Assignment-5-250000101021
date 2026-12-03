# Write a program to copy the contents of one text file into another file.

source = input("Source filename: ")
destination = input("Destination filename: ")
try:
    with open(source, "r") as src:
        content = src.read()
    with open(destination, "w") as dst:
        dst.write(content)
    print("File copied.")
except OSError as error: 
    print("File error:", error)

