# Write a program to append additional text to an existing file.

with open("notes.txt", "w") as f:
    f.write("First line\n")

with open("notes.txt", "a") as f:
    f.write("This line was appended\n")

with open("notes.txt") as f:
    print(f.read())
