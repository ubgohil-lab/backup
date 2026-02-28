#second largest
lst = [10, 5, 20, 8, 20]

first = second = float('-inf')

for x in lst:
    if x > first:
        second = first
        first = x
    elif x != first and x > second:
        second = x

print(second)   

#reverse
lst = [1, 2, 3, 4, 5, 6]
start, end = 2, 4

lst[start:end+1] = lst[start:end+1][::-1]
print(lst)

#remove duplicate
lst = [1, 2, 2, 3, 1, 4]
res = []

for x in lst:
    if x not in res:
        res.append(x)

print(res)

#freq count
lst = [2, 3, 2, 4, 3, 2]
freq = []

for x in lst:
    found = False
    for i in range(len(freq)):
        if freq[i][0] == x:
            freq[i] = (x, freq[i][1] + 1)
            found = True
            break
    if not found:
        freq.append((x, 1))

print(freq)

#
lst = list(map(int, input("Enter the list: ").split()))
result = []

for x in lst:
    if x not in [i[0] for i in result]:
        result.append((x, lst.count(x)))

print(result)


#target sum
lst = [1, 2, 3, 4, 5]
target = 5
pairs = []

for i in range(len(lst)):
    for j in range(i+1, len(lst)):
        if lst[i] + lst[j] == target:
            pairs.append((lst[i], lst[j]))

print(pairs)

#sum
lst = [16, 4, 3, 2, 1]
count = 0

for i in range(len(lst)):
    if lst[i] > sum(lst[i+1:]):
        count += 1

print(count)

s[-1:] + s[:-1]
