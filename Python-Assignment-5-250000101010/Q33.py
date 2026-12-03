# Write a program to count the number of digits and special characters in a text file.

with open("sample.txt", "w") as f:
    f.write("Python3 is #1 language in 2024!\n")

with open("sample.txt") as f:
    text = f.read()
digits = sum(1 for c in text if c.isdigit())
special = sum(1 for c in text if not c.isalnum() and not c.isspace())
print("Digits             =", digits)
print("Special characters =", special)
