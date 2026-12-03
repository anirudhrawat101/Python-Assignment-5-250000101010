# Write a program to display the contents of a file in reverse order of lines.

with open("sample.txt", "w") as f:
    f.write("First line\nSecond line\nThird line\nFourth line\n")

with open("sample.txt", "r") as f:
    lines = f.readlines()
for line in reversed(lines):
    print(line.strip())
