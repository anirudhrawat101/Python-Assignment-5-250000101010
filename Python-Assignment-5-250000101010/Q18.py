# Write a program to write student details such as name, roll number and marks into a file.

students = [("Anirudh", 250000101010, 86), ("Amit", 102, 74), ("Neha", 103, 91)]
with open("student_details.txt", "w") as f:
    f.write("Name,Roll No,Marks\n")
    for name, roll, marks in students:
        f.write(f"{name},{roll},{marks}\n")

print(open("student_details.txt").read())
