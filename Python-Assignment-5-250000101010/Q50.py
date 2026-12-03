# Write a program to create a text file, write data into it, read its contents, close it and finally delete it.

import os

f = open("lifecycle.txt", "w")        # create
f.write("Temporary data\nSecond line\n")   # write
f.close()

f = open("lifecycle.txt", "r")        # read
print(f.read())
f.close()                              # close

os.remove("lifecycle.txt")             # delete
print("File deleted:", not os.path.exists("lifecycle.txt"))
