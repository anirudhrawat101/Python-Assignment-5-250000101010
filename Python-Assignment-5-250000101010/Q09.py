# Write a program to display only those lines of a file that contain a particular word.

with open("sample.txt", "w") as f:
    f.write("Python is fun\nJava is popular\nI love Python programming\nC is fast\n")

word = "Python"
with open("sample.txt", "r") as f:
    for line in f:
        if word in line:
            print(line.strip())
