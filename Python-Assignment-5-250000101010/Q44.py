# Write a program to delete an existing file using the os module.

import os

with open("delete_me.txt", "w") as f:
    f.write("temporary")

print("Before delete:", os.path.exists("delete_me.txt"))
os.remove("delete_me.txt")
print("After delete :", os.path.exists("delete_me.txt"))
