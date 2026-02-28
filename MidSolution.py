from itertools import permutations

nums = [2, 3, 4, 6]
result = []

for t in permutations(nums, 4):
    a, b, c, d = t
    if a * b == c * d:
        result.append(t)

print(result)

#----------------------------------------------
nums = [2, 3, 4, 6]
result = []

for i in range(len(nums)):
    for j in range(len(nums)):
        if j == i:
            continue
        for k in range(len(nums)):
            if k == i or k == j:
                continue
            for l in range(len(nums)):
                if l == i or l == j or l == k:
                    continue
                a, b, c, d = nums[i], nums[j], nums[k], nums[l]
                if a * b == c * d:
                    result.append((a, b, c, d))

print(result)

#----------------------------------------------------------

lst = [14, 32, 43, 64, 35, 62]
start, end = 2, 4

lst = lst[start:end+1][::-1]
print(lst)


x = frozenset([10, 20, 30])

y = x.add(40)

print(x)
print(y)

s = set()
s.add((1, 2))
s.add([3, 4])
print(s)


#=============================================================

def replace_repetitive_chars(s):
    if len(s) == 0:
        return s

    result = s[0]   

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            result += '&'
        else:
            result += s[i]

    return result

string = input("Enter a string: ")
output = replace_repetitive_chars(string)
print(output)


#==========================================
s = "###Hello"
print(s.lstrip('#'))

#=========================================
s = "learning python programming"
print(s.rfind("python"))

#=======================================
#Mid paper solution####################
# Input: space-separated integers
nums = list(map(int, input().split()))

# Filter even numbers
even_nums = list(filter(lambda x: x % 2 == 0, nums))

# Output
print(*even_nums)
#==================================
def add(farg, *args):
    print("formal args:", farg)
    sum = 0
    for i in args:
        sum += i
    print(sum + farg)

add(10, 13, 23, 9)
#==================================
def replace_repeated(s):
    result = s[0]  # first character
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            result += "&"
        else:
            result += s[i]
    return result

# Example
string = input("Enter a string: ")
print(replace_repeated(string))

#=======================================


