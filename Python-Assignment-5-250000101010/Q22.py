# Write a program to demonstrate opening a file in write mode (w).

with open("data.txt", "w") as f:
    f.write("Write mode creates the file or overwrites it.\n")
print(open("data.txt").read())
