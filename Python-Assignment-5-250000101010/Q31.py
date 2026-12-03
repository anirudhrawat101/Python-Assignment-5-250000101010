# Write a program to count the number of vowels in a text file.

with open("sample.txt", "w") as f:
    f.write("File handling in Python\n")

with open("sample.txt") as f:
    text = f.read().lower()
vowels = sum(1 for ch in text if ch in "aeiou")
print("Number of vowels =", vowels)
