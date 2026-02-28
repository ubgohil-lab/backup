# Reverse the elements of a list between two given indices.
# Example Input: lst = [1, 2, 3, 4, 5, 6], start = 2, end = 4
# Expected Output: [1, 2, 5, 4, 3, 6]

lst = [1, 2, 3, 4, 5, 6]
start = 2
end = 4

lst[start:end+1] = lst[start:end+1][::-1]

#lst = lst[2:4][::-1]
print(lst)

#iteration in List
# list = [20,30,40]
# sum = 0
# for i in list:
#     sum += i
# print(sum)

# list1 = [30,40,50]
# sum = 0
# for i in range(len(list1)):
#     sum += list1[i]
# print(sum)


# L = [00,10,20,30,40,50,60,70]

# L.pop()
# print(L)

# L.pop(1)
# print(L)

# del(L[2])
# print(L)

# L.append(50)
# print(L)

# L.remove(50) #2 same element, remove first one
# print(L)


#convert List to string and back

s = "25CP001"
print(s)

print(list(s))

print(s.split('0'))

L = ['A', 'B', 'C']
print(''.join(L))
print('*'.join(L))