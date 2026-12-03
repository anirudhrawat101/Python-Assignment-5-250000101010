# Write a program to accept text from the user and store it in a file.

text = input("Enter text to store: ")
with open("user_text.txt", "w") as f:
    f.write(text)
print("Text saved. File now contains:")
with open("user_text.txt") as f:
    print(f.read())
