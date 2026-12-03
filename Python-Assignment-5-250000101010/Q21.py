# Write a program to demonstrate opening a file in read mode (r).

with open("data.txt", "w") as f:
    f.write("Read mode demonstration\n")

with open("data.txt", "r") as f:
    print(f.read())
try:
    open("missing.txt", "r")
except FileNotFoundError:
    print("Read mode raises an error if the file does not exist")
