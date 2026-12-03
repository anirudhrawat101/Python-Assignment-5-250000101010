# Write a program to read all lines of a file using the readlines() function.

with open("sample.txt", "w") as f:
    f.write("Apple\nBanana\nCherry\n")

with open("sample.txt", "r") as f:
    lines = f.readlines()
print(lines)
for line in lines:
    print(line.strip())
