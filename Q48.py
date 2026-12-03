# Write a program to demonstrate the use of os.path.exists() and os.path.getsize().

import os
path = input("Enter path: ")
print("Exists:", os.path.exists(path))
if os.path.exists(path): 
    print("Size in bytes:", os.path.getsize(path))
else: 
    print("Size unavailable because path does not exist.")

