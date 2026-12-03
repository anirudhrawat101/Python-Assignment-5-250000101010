# Write a program to search for a specific word in a file and display whether it exists.

with open("sample.txt", "w") as f:
    f.write("Learning Python is enjoyable\n")

word = "Python"
with open("sample.txt") as f:
    if word in f.read():
        print(f"'{word}' exists in the file")
    else:
        print(f"'{word}' does not exist in the file")
