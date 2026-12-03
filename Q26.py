# Write a program to demonstrate opening a file in append and read mode (a+).

with open("mode_aplus.txt", "w") as f: 
    f.write("Existing text.")
with open("mode_aplus.txt", "a+") as f:
    f.write(" Added text.")
    f.seek(0)
    print(f.read())

