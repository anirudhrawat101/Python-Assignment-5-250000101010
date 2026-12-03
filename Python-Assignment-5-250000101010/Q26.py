# Write a program to demonstrate opening a file in append and read mode (a+).

with open("data.txt", "w") as f:
    f.write("First line\n")

with open("data.txt", "a+") as f:
    f.write("Second line appended\n")
    f.seek(0)
    print(f.read())
