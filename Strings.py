#1 Print total substring and print count 
s = 'abcd'
count = 0
for i in range(len(s)):
    for j in range(i+1, len(s)+1):
        print(s[i:j])
        count +=1 

print(count)

#2 Check whether a given substring exists in the main string.

s = 'urvashi'
ss = 'rva'

if ss in s:
    print('substring found')
else:
    print('substring not found')

#3 Substrings of length k
s = 'BVMEngineering'
k = 3
count = 0
for i in range(len(s)-k+1):
    print(s[i:i+k])
    count +=1
print(count)
        
#4 Longest substring without repeating characters
s = "abcabcbb"
max_len = 0
for i in range(len(s)):
    seen = ""
    for j in range(i, len(s)):
        if s[j] in seen:
            break
        seen += s[j]
        max_len = max(max_len, len(seen))

print(max_len)

#5 longest substring of k
s = "bcdaza"
k = 2

max_sub = s[0:k]

for i in range(len(s) - k + 1):
    sub = s[i:i+k]
    if sub > max_sub:
        max_sub = sub

print(max_sub)

#1
class Student:
    pass
c1 = Student()
print(id(c1))

#2
class Student:
    
    id = 101
    name = 'abc'

    def disply_msg():
        print(Student.id)
        print(Student.name)
       
Student.disply_msg()

#3

class Demo:
    x = 10

p1 = Demo()
print(p1.x)

del p1
print(id(p1))

#4
class Check:
    def __init__(self):
        print("Address of self = ", id(self))

obj = Check()
print("Address of class object = ", id(obj))


class Bank:
    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.balance = balance

    def display(self):
        print(self.acc_no, self.balance)

    def withrow(self, amount):
        self.balance = self.balance- amount
        print(self.balance)

p1 = Bank(101, 1000)
p1.withrow(500)
p1.display()