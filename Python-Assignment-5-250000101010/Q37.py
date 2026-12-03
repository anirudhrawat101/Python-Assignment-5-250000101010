# Write a program to read a file and display only those lines that start with a particular character.

with open("sample.txt", "w") as f:
    f.write("Python\nJava\nPerl\nC\nPHP\n")

ch = "P"
with open("sample.txt") as f:
    for line in f:
        if line.startswith(ch):
            print(line.strip())
