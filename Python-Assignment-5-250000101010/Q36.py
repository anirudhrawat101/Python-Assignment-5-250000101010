# Write a program to find the longest word in a text file.

with open("sample.txt", "w") as f:
    f.write("Programming in Python is extraordinarily simple\n")

with open("sample.txt") as f:
    words = f.read().split()
longest = max(words, key=len)
print("Longest word =", longest)
