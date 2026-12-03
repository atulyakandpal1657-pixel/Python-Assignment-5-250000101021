# Write a program to demonstrate opening a file in read and write mode (r+).

with open("mode_rplus.txt", "w") as f: 
    f.write("Hello")
with open("mode_rplus.txt", "r+") as f:
    print("Original:", f.read())
    f.seek(0)
    f.write("Hallo")
with open("mode_rplus.txt", "r") as f: 
    print("Updated:", f.read())

