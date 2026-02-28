s = "abbbab"
max_sub = ""

for i in range(len(s)):
    temp = ""
    for j in range(i, len(s)):
        if s[j] in temp:
            break
        temp += s[j]
    if len(temp) > len(max_sub):
        max_sub = temp

print(max_sub)

#2
s = "abbbab"
max_sub = ""
current = s[0]

for i in range(1, len(s)):
    if s[i] == s[i-1]:
        current += s[i]
    else:
        if len(current) > len(max_sub):
            max_sub = current
        current = s[i]

if len(current) > len(max_sub):
    max_sub = current

print(max_sub)



def changevalue(num):
    print("the num is:", num)
    num = 40
    print("the num is : ",  num)

x = 70
changevalue(x)
print(x)