# Write a program to check whether a specified file exists using standard file-related functions.

import os

with open("exists.txt", "w") as f:
    f.write("hello")

for name in ("exists.txt", "nothere.txt"):
    if os.path.exists(name):
        print(name, "-> exists")
    else:
        print(name, "-> does not exist")
