# Write a program to merge the contents of two text files into a third file.

file1 = input("First filename: ")
file2 = input("Second filename: ")
output = input("Output filename: ")
try:
    with open(file1, "r") as f: 
        a = f.read()
    with open(file2, "r") as f: 
        b = f.read()
    with open(output, "w") as f: 
        f.write(a + "\n" + b)
    print("Files merged into", output)
except OSError as error: 
    print("File error:", error)

