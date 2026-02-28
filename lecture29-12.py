#1 sorting
L = [20,30,40,12]
L1 = L.sort()
print(L1) #none #not created a new list
print(L) #sorted list
L2 = sorted(L)
print(L2)

#2 remove duplicate
def remove_dup(L1,L2):
    for e in L1[:]: #create a copy of L1
        if e in L2:
            L1.remove(e)
    return L1 

L3= [1,2,3,4]
L4 =[1,2,5,6]
L5 = remove_dup(L3,L4)
print(L5)

#3 User input1
List1 = list(map(int, input("Enter the element of list:").split()))
print(List1)

#4 user input 2
a = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    element = input(f"Enter element {i+1}: ")
    a.append(element)
print("List:", a)

#5 tuple userinput and find the ferq
t = tuple(map(int,(input("Enter the tuple element:").split())))
print(t)
n = int(input("Enter the element:"))
count = 0
for e in t:
    if e == n:
        count += 1
print(n, count)

#6 demo with list
def find_name(student, name, grade, sub):
    index = name.index(student)
    return grade[index], sub[index]

name = ['abc','pqr']
grade= ['A','B']
sub = ['python', 'c']

grade, sub = find_name('abc', name, grade, sub)
print("grade:", grade)
print("sub", sub)

#3 by using disc
def find_name(students, student):
    return student[students]
student = {
    'abc': ('A','python'),
    'pqr': ('B','C')
}
grade, sub = find_name('abc', student)
print(grade)
print(sub)

#4 disc create, delete
mydict = {
    101 : 'abc',
    102 : 'pqr'
}
del mydict[101]
print(mydict)
mydict.clear()
del mydict 
print(mydict.keys())
print(mydict.values())
print(mydict.items())
for e,l in mydict.items():
    print(e,l)
mydict = {}
id = [1,2,3]
rank = [2,3,4]
for i in range(len(id)):
    mydict[id[i]] = rank[i]
print(mydict)