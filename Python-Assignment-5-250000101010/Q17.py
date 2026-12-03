# Write a program to copy the contents of one text file into another file.

with open("source.txt", "w") as f:
    f.write("This content will be copied.\nSecond line.\n")

with open("source.txt", "r") as src, open("destination.txt", "w") as dst:
    dst.write(src.read())

print("Copied content:")
print(open("destination.txt").read())
