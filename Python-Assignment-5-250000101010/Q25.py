# Write a program to demonstrate opening a file in write and read mode (w+).

with open("data.txt", "w+") as f:      # truncates existing content
    f.write("Written using w+ mode")
    f.seek(0)
    print("Read back:", f.read())
