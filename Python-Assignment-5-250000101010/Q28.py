# Write a program to change the file pointer position using seek().

with open("data.txt", "w") as f:
    f.write("0123456789")

with open("data.txt", "r") as f:
    f.seek(5)
    print("After seek(5), tell() =", f.tell())
    f.seek(0)
    print("After seek(0), tell() =", f.tell())
