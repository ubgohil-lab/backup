t = (1, 1, 1, 2, 2, 3, 1, 1)
compressed = ()
n = len(t)

if n != 0:
    count = 1
    for i in range(1, n):
        if t[i] == t[i-1]:
            count += 1
        else:
            compressed += ((t[i-1], count),)
            count = 1
    compressed += ((t[-1], count),)

print(compressed)
