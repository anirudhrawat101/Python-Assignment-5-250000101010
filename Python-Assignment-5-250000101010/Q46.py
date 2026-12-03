# Write a program to display all filenames present in a specified directory.

import os

os.makedirs("demo_dir", exist_ok=True)
for name in ("a.txt", "b.txt", "c.py"):
    open(os.path.join("demo_dir", name), "w").close()

for filename in sorted(os.listdir("demo_dir")):
    print(filename)
