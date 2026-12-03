# Write a program to read a file and write its contents into another file in reverse character order.

source = input("Source filename: ")
destination = input("Destination filename: ")
try:
    with open(source, "r") as src: 
        text = src.read()
    with open(destination, "w") as dst: 
        dst.write(text[::-1])
    print("Reversed content written to", destination)
except OSError as error: 
    print("File error:", error)

