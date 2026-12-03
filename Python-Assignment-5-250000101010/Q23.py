# Write a program to demonstrate opening a file in append mode (a).

with open("data.txt", "w") as f:
    f.write("Existing line\n")
with open("data.txt", "a") as f:
    f.write("New line added at the end\n")
print(open("data.txt").read())
