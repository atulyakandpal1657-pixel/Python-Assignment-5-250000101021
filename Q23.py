# Write a program to demonstrate opening a file in append mode (a).

with open("mode_append.txt", "a") as f: 
    f.write("Appended text.\n")
print("Data appended to mode_append.txt.")

