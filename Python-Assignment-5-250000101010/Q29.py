# Write a program to read a file from a specified file pointer position.

with open("data.txt", "w") as f:
    f.write("Python Programming Language")

with open("data.txt", "r") as f:
    f.seek(7)
    print("Content from position 7:", f.read())
