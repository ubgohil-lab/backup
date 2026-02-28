#1
f = open("abc.txt", "r")
print(f.read())
f.close()


#2
f = open("abc.txt", "w")
f.write("Hello Python\n")
f.write("File handling example")
f.close()

#3
f = open("abc.txt", "a")
f.write("\nThis is appended text")
f.close()

#4
f = open("abc.txt", "r")
print(f.read())
f.close()

#5 read line by line
f = open("abc.txt", "r")
for line in f:
    print(line.strip())
f.close()

#6 no need to close file, prevent memory leackage
with open("abc.txt", "r") as f:
    content = f.read()
    print(content)

#7 read specific char
with open("abc.txt", "r") as f:
    print(f.read(5))

#8 
f = open("abc.txt", "r")
print(f.readline())    # One line
print(f.readlines())   # List of lines
f.close()

#9
with open("abc.txt", "r") as f:
    print(f.tell())     # Current position
    f.read(5)
    f.seek(0)
    print(f.read())

#10
with open("abc.txt", "r") as src:
    with open("dest.txt", "w") as dst:
        dst.write(abc.read())

#11
with open("abc.txt", "r") as f:
    text = f.read()

lines = text.count("\n") + 1
words = len(text.split())
chars = len(text)

print(lines, words, chars)

#12
try:
    f = open("employee.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("File not found")
finally:
    print("hi")
    if 'f' in locals():
        f.close()

#13
import os

if os.path.exists("abc.txt"):
    print("File exists")
else:
    print("File does not exist")

#14 binary file pdf/jpg
with open("photo.jpg", "rb") as f:
    data = f.read()

#15
with open("students.txt", "a") as f:
    name = input("Enter name: ")
    marks = input("Enter marks: ")
    f.write(f"{name},{marks}\n")

with open("students.txt", "r") as f:
    for line in f:
        name, marks = line.strip().split(",")
        print("Name:", name, "Marks:", marks)


import sys
print(sys.path)

