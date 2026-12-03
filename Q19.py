# Write a program to store the multiplication table of a given number in a text file.

n = int(input("Enter number: "))
with open("table.txt", "w") as file:
    for i in range(1, 11): 
        file.write(f"{n} x {i} = {n*i}\n")
print("Multiplication table saved in table.txt.")

