import os

print(os.getcwd()) #current Dir


print(os.listdir())        # current directory
print(os.listdir("D:/"))   # specific directory



os.mkdir("test")      # create single folder
os.makedirs("a/b/c")  # create nested folders

os.rmdir("test")      # delete empty folder


# # print(os.path.exists("employee.txt"))
# # print(os.path.isfile("file.txt"))
# # print(os.path.isdir("206CP"))

# # path = "D:/data/file.txt"

# # print(os.path.basename(path))   # file.txt
# # print(os.path.dirname(path))    # D:/data
# # print(os.path.split(path))      # ('D:/data', 'file.txt')
# # print(os.path.splitext(path))   # ('file', '.txt')


# # path = os.path.join("D:", "data", "file.txt")
# # print(path)

# # os.rename("old.txt", "new.txt")

# os.system("dir")

#-----------------------------------------------------------------------------------#

# import sys
# print(sys.argv)

# import sys

# # n = int(sys.stdin.readline())
# # print(n)


# a = 6
# print(sys.getsizeof(a))

import sys

a = int(sys.argv[1])
b = int(sys.argv[2])

print("Sum =", a + b)


a = 10
print(id(a))
b = 20
print(id(b))