numbers = [1, 2, 2, 2, 3, 4, 5, 5]
print(list((set(numbers))))

language = "Python"

print(set(language))


sn = {"apple", "banana", "orange"}
sn.add("fruits")
print(sn)

s2 = {10,20,30}
sn.update(s2)
print(sn)

s3 = frozenset({'a','b','c'})
print(s3)
s3.add('d')
print(s3)

print(hash('a'))
print(hash('b'))
print(hash('c'))


# s3.add('d')
# print(s3)
s3.update(sn)
print(s3)


s2 ={ 10,20,30,'abc'}
s2.remove('abc')
s2.discard(30)
print(s2)


#user input set

n = int(input("Enter the number"))
s = set()

for i in range(n):
    i = int(input("Enter the element"))
    s.add(i)
print(s)


#user input 2

s = set(map(int, input("Enter the num:").split()))
print(s)

#set methods

from itertools import combinations

s = {1,2,3,4}
k = 2

subsets= list(combinations(s,k))
print(subsets)



s1 = {10,20,30}
s2 = {10,30,40}

s3 = s1 | s2  #union 
print(s3)

s3 = s1-s2 #diff
print(s3)

s3 = s1 & s2 #intersection
print(s3)

