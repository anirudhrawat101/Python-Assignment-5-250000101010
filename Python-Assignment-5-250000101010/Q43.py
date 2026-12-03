# Write a program to rename an existing file using the os module.

import os

with open("old_name.txt", "w") as f:
    f.write("rename me")

os.rename("old_name.txt", "new_name.txt")
print("old_name.txt exists:", os.path.exists("old_name.txt"))
print("new_name.txt exists:", os.path.exists("new_name.txt"))
