# Write a program to count the total number of characters in a text file.

with open("sample.txt", "w") as f:
    f.write("Hello Python\nFile Handling\n")

with open("sample.txt", "r") as f:
    data = f.read()
print("Total characters =", len(data))
