# Write a program to merge the contents of two text files into a third file.

with open("file1.txt", "w") as f:
    f.write("Content of file one\n")
with open("file2.txt", "w") as f:
    f.write("Content of file two\n")

with open("merged.txt", "w") as out:
    for name in ("file1.txt", "file2.txt"):
        with open(name) as f:
            out.write(f.read())

print(open("merged.txt").read())
