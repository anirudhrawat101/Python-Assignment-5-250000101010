# Write a program to store the first 100 natural numbers in a text file.

with open("numbers.txt", "w") as f:
    for i in range(1, 101):
        f.write(str(i) + "\n")

with open("numbers.txt") as f:
    nums = f.read().split()
print("Numbers stored:", len(nums), "| First:", nums[0], "| Last:", nums[-1])
