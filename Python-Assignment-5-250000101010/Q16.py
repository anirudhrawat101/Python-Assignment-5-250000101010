# Write a program to demonstrate the difference between write mode and append mode.

with open("demo.txt", "w") as f:
    f.write("Original text\n")

with open("demo.txt", "a") as f:
    f.write("Appended text\n")
print("After append mode:")
print(open("demo.txt").read())

with open("demo.txt", "w") as f:
    f.write("Overwritten text\n")
print("After write mode (old content erased):")
print(open("demo.txt").read())
