# Write a program to count the total number of lines in a text file.

with open("sample.txt", "w") as f:
    f.write("one\ntwo\nthree\nfour\n")

with open("sample.txt", "r") as f:
    count = len(f.readlines())
print("Total lines =", count)
