# Write a program to rename a text file and then display its contents.

import os

with open("before.txt", "w") as f:
    f.write("Content stays the same after renaming.\n")

os.rename("before.txt", "after.txt")
with open("after.txt") as f:
    print(f.read())
