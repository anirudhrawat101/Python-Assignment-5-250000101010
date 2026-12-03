# Write a program to demonstrate the use of os.path.exists() and os.path.getsize().

import os

with open("size_demo.txt", "w") as f:
    f.write("Twelve bytes")

if os.path.exists("size_demo.txt"):
    print("File exists")
    print("Size =", os.path.getsize("size_demo.txt"), "bytes")
