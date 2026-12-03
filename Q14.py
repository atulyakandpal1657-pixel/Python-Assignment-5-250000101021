# Write a program to accept text from the user and store it in a file.

text = input("Enter text to save: ")
with open("user_text.txt", "w") as file:
    file.write(text)
print("Text saved.")

