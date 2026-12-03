# Write a program to count the number of uppercase and lowercase letters in a file.

with open("sample.txt", "w") as f:
    f.write("Python Is A Great Language\n")

with open("sample.txt") as f:
    text = f.read()
print("Uppercase letters =", sum(1 for c in text if c.isupper()))
print("Lowercase letters =", sum(1 for c in text if c.islower()))
