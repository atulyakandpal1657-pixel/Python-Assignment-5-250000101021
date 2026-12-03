# Write a program to demonstrate opening a file in read mode (r).

with open("mode_read.txt", "w") as f: 
    f.write("Read mode example.")
with open("mode_read.txt", "r") as f: 
    print(f.read())

