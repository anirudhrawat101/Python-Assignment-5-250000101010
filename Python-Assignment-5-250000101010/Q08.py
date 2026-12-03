# Write a program to count the total number of words in a text file.

with open("sample.txt", "w") as f:
    f.write("Python is simple\nand very powerful\n")

with open("sample.txt", "r") as f:
    words = f.read().split()
print("Total words =", len(words))
