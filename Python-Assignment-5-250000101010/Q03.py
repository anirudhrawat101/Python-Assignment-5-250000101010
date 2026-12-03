# Write a program to read only the first 10 characters from a file.

with open("sample.txt", "w") as f:
    f.write("Python Programming Language")

with open("sample.txt", "r") as f:
    print(f.read(10))
