'''“Whenever you hear count, frequency, seen before, or mapping,
think dictionary.”'''

#1 Find element comes max time
n = list(map(int, input().split()))
freq = {}

for x in n:
    freq[x] = freq.get(x, 0) + 1

print(max(freq, key=freq.get))
print(freq)


#2 check duplicate
arr = input().split()
seen = {}

dup = False
for x in arr:
    if x in seen:
        dup = True
        break
    seen[x] = 1

print(dup)

#3 sum of two
arr = list(map(int, input().split()))
target = int(input())

seen = {}

for i, num in enumerate(arr):
    if target - num in seen:
        print("Indices:", seen[target - num], i)
        print("Elements:", target - num, num)
        break
    seen[num] = i

#4 Print first element that appears only once.
arr = input().split()
freq = {}

for x in arr:
    freq[x] = freq.get(x, 0) + 1

ans = -1
for x in arr:
    if freq[x] == 1:
        ans = x
        break

print(ans)

