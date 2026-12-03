# Write a program to read a file and write its contents into another file in reverse character order.

with open("input.txt", "w") as f:
    f.write("Python")

with open("input.txt") as src, open("reversed.txt", "w") as dst:
    dst.write(src.read()[::-1])

print(open("reversed.txt").read())
