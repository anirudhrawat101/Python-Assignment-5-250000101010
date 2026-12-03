# Write a program to read a file line by line using the readline() function.

with open("sample.txt", "w") as f:
    f.write("Line one\nLine two\nLine three\n")

with open("sample.txt", "r") as f:
    line = f.readline()
    while line:
        print(line, end="")
        line = f.readline()
