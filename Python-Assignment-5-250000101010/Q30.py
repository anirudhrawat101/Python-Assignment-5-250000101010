# Write a program to demonstrate the use of close() and check whether a file is closed.

f = open("data.txt", "w")
f.write("Closing demonstration")
print("Is file closed before close()? ", f.closed)
f.close()
print("Is file closed after close()?  ", f.closed)
