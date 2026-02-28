s = input("Enter string: ")

max_len = 0

for i in range(len(s)):
    current = ""
    for j in range(i, len(s)):
        if s[j] in current:
            break
        current += s[j]
    max_len = max(max_len, len(current))

print("Length of longest substring:", max_len)

s = input("Enter string: ")

longest = ""

for i in range(len(s)):
    current = ""
    for j in range(i, len(s)):
        current += s[j]
        if current == current[::-1] and len(current) > len(longest):
            longest = current

print("Longest palindromic substring:", longest)
print("Length:", len(longest))


def rotate_right(s, k):
    k = k % len(s)          
    return s[-k:] + s[:-k] if k != 0 else s

data = ["python", "java", "c++", "go"]

result = [rotate_right(s, i) for i, s in enumerate(data)]
print(result)
