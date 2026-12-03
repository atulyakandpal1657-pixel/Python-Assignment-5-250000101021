# Write a program to write multiple lines into a file using the writelines() function.

lines = ["Python\n", "File handling\n", "Using writelines()\n"]
with open("lines.txt", "w") as file:
    file.writelines(lines)
print("Lines written successfully.")

