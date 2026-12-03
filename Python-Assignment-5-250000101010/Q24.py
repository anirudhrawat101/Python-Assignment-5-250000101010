# Write a program to demonstrate opening a file in read and write mode (r+).

with open("data.txt", "w") as f:
    f.write("Hello World")

with open("data.txt", "r+") as f:
    print("Read   :", f.read())
    f.seek(0)
    f.write("HELLO")          # overwrites from the start without erasing the rest
    f.seek(0)
    print("Updated:", f.read())
