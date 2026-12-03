# Write a Python program to open an existing text file in read mode and display its contents.

with open("sample.txt", "w") as f:
    f.write("Python is a high-level language.\nIt is easy to learn.\nFile handling is simple.\n")

file = open("sample.txt", "r")
print(file.read())
file.close()
