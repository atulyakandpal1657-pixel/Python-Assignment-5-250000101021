# Write a program to change the file pointer position using seek().

with open("seek_demo.txt", "w") as f: 
    f.write("Python Programming")
with open("seek_demo.txt", "r") as f:
    f.seek(7)
    print("After seek(7):", f.read())

