# Write a program to demonstrate opening a file in write and read mode (w+).

with open("mode_wplus.txt", "w+") as f:
    f.write("Write and read mode")
    f.seek(0)
    print(f.read())

