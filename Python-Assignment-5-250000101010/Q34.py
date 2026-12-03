# Write a program to count the occurrences of a particular word in a text file.

with open("sample.txt", "w") as f:
    f.write("python is great and python is easy\nI love python\n")

word = "python"
with open("sample.txt") as f:
    words = f.read().lower().split()
print(f"'{word}' occurs {words.count(word)} time(s)")
