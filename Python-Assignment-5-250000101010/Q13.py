# Write a program to write multiple lines into a file using the writelines() function.

lines = ["Python\n", "Java\n", "C++\n", "JavaScript\n"]
with open("languages.txt", "w") as f:
    f.writelines(lines)

with open("languages.txt", "r") as f:
    print(f.read())
