# Write a program to display the current file pointer position using tell().

with open("data.txt", "w") as f:
    f.write("Python Programming")

with open("data.txt", "r") as f:
    print("Initial position :", f.tell())
    f.read(6)
    print("After reading 6  :", f.tell())
    f.read()
    print("After reading all:", f.tell())
