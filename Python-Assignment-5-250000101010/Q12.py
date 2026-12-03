# Write a program to write five student names into a text file.

students = ["Anirudh", "Amit", "Neha", "Riya", "Karan"]
with open("students.txt", "w") as f:
    for name in students:
        f.write(name + "\n")

with open("students.txt", "r") as f:
    print(f.read())
