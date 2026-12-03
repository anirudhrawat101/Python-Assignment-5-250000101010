# Write a program to check whether a specified path represents a file or directory.

import os

os.makedirs("folder1", exist_ok=True)
with open("file1.txt", "w") as f:
    f.write("x")

for path in ("folder1", "file1.txt", "unknown"):
    if os.path.isfile(path):
        print(path, "-> is a file")
    elif os.path.isdir(path):
        print(path, "-> is a directory")
    else:
        print(path, "-> path does not exist")
