#list
lst = [10, 20, 30, 40]
print(lst)
#User input with map fucntion
lst = list(map(int, input("Enter numbers: ").split()))
print(lst)
#User input with for loop
#Operations
lst.append(50)        # add at end
lst.insert(1, 15)     # insert at index
lst.remove(20)        # remove element
lst.pop()             # remove last
lst.sort()
lst.reverse()
print(len(lst))

#Aliasing (same memory)
a = [1, 2, 3]
b = a
b.append(4)
print(a)   

#Cloning
a = [1, 2, 3]
b = a[:]
b.append(4)
print(a)   # [1,2,3]

#Tupple
t = (10, 20, 30)
print(t)

t = tuple(map(int, input("Enter numbers: ").split()))
print(t)

#Set
s = {10, 20, 30, 20}
print(s)

s = set(map(int, input("Enter values: ").split()))
print(s)

#Set Operation
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)   # union
print(a & b)   # intersection
print(a - b)   # difference

#Dict
d = {1: "A", 2: "B", 3: "C"}
print(d)

#
d = {}
n = int(input("Enter number of items: "))

for i in range(n):
    k = input("Key: ")
    v = input("Value: ")
    d[k] = v

print(d)

d[4] = "D"
d.update({5: "E"})
d.pop(2)
print(d.keys())
print(d.values())
print(d.items())

lst = [1, 2, 3, 4]
res = list(map(lambda x: x*x, lst))
print(res)


keys = list(map(int, input("Enter keys: ").split()))
values = list(map(str, input("Enter values: ").split()))

d = dict(zip(keys, values))
print(d)


#pass group of element in fun

def cal(lst):
    n = len(lst)
    sum = 0
    for i in lst:
        sum += i
    return sum
print("enter the list:")

lst = [int(x) for x in input().split()]
s = cal(lst)
print(s)
