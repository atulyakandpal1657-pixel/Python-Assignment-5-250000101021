# Write a program to write five student names into a text file.

names = ["Aman", "Riya", "Karan", "Neha", "Rahul"]
with open("students.txt", "w") as file:
    for name in names: 
        file.write(name + "\n")
print("Five names written to students.txt.")

