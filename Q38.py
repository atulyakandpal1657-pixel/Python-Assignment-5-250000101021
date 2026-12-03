# Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.

source = input("Source filename: ")
destination = input("Destination filename: ")
try:
    with open(source, "r") as src: 
        text = src.read()
    with open(destination, "w") as dst: 
        dst.write(text.upper())
    print("Uppercase content written to", destination)
except OSError as error: 
    print("File error:", error)

