num = (10,'python',3.14,'hello',42)

lst = [int(input('Enter a new element:'))]
new = tuple(lst)
pos = 0

#copy form 0th to the pos into another tupple

num1 = num[0:pos-1] #copy [0:2]

#concate new element at pos-1

num1 = num1+new

num = num1+num[pos:]
print(num)


nums = [2, 3, 4, 6]
result = []

for i in nums:
    for j in nums:
        if i * j == 12:
            result.append((i, j))

print(tuple(result))


from itertools import permutations

nums = [2, 3, 4, 6]

# generate permutations of length 4
perm = list(permutations(nums, 4))

# take first 8 valid tuples
result = perm[:8]

print(result)

from itertools import permutations

nums = [2, 3, 4, 6]
result = []

for t in permutations(nums, 4):
    a, b, c, d = t
    if a * b == c * d:
        result.append(t)

print(result)


