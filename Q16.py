# Write a program to demonstrate the difference between write mode and append mode.

with open("mode_demo.txt", "w") as file: 
    file.write("Written using w mode.\n")
with open("mode_demo.txt", "a") as file: 
    file.write("Added using a mode.\n")
with open("mode_demo.txt", "r") as file: 
    print(file.read())

