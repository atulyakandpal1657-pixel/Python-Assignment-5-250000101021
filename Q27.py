# Write a program to display the current file pointer position using tell().

with open("pointer.txt", "w") as f: 
    f.write("Python")
with open("pointer.txt", "r") as f:
    print("Initial position:", f.tell())
    f.read(3)
    print("After reading 3 characters:", f.tell())

