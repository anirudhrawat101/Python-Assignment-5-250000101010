# Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.

with open("input.txt", "w") as f:
    f.write("convert this text to uppercase\n")

with open("input.txt") as src, open("output.txt", "w") as dst:
    dst.write(src.read().upper())

print(open("output.txt").read())
