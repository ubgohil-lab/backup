for i in range(1, 6):
    for j in range(1,i+1):
        print(i, end = " ")

    print()
   
def palindrome(num):
    original = num
    reverse = 0

    count = 0

    while num >= 0:

        reverse = reverse * 10  + (num % 10)
        num //= 10
        count = count +1
    
    print(reverse)
    print(count)

    return reverse == original 


x = palindrome(5)
print(x)


#===========================================================
lst = list(map(int,(input("Enter the numbers:").split())))
def findavg(lst):
    n = len(lst)
    sum = 0
    for i in lst:
        sum =+ i
        avg = sum/n

        count = 0
        for i in lst:
            if i >avg:
                count += 1

    return sum, avg, count
m , n , r= findavg(lst)
print(m,n,r)

#====================================================================
temps = list(map(int, input().split()))

result = []
for t in temps:
    if t > 50:
        result.append(t)

if result:
    print(result)
else:
    print(0)
#===============================================================
lst = list(map(int, input().split()))

isincrease = True

for i in range(len(lst) - 1):
    if lst[i] >= lst[i + 1]:
        isincrease = False
        break

print(isincrease)












         
