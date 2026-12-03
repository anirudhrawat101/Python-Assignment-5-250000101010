# Write a program to display the name and other available information of a file using appropriate file-related functions.

import os
import time

with open("info.txt", "w") as f:
    f.write("File information demo")

f = open("info.txt")
print("Name        :", f.name)
print("Mode        :", f.mode)
print("Closed      :", f.closed)
f.close()
print("Size (bytes):", os.path.getsize("info.txt"))
print("Absolute path:", os.path.basename(os.path.abspath("info.txt")))
print("Last modified:", time.strftime("%Y", time.localtime(os.path.getmtime("info.txt"))), "(year)")
