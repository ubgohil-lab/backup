# print('hello')
# print("hello")

# a = 2
# b = 3

# print(a+b)

# if(a>b):
#     print('a is greater')
# else: 
#     print('b is greater')

# n =4
# if n <1:
#     print("not prime")
# else: 
#     flag = 1
#     for i in range(2, n):
#         if n % i ==0:
#             flag = 0
#             break


# if flag ==1 :
#     print('prime')

# else: 
#     print('not prime')



# list1= [10,20,30,40]

# list1[1:3]= list1[1:3][::-1]

# print(list1)


# d = {"a": 1, "b": 2}

# for key in d:
#     print(key)

# for value in d.values():
#     print(value)

# for k, v in d.items():
#     print(k, v)


lst = list(map(int, input("Enter numbers: ").split()))
print(lst)

#way-2
n = int(input("How many elements? "))
lst = []

for i in range(n):
    x = int(input(f"Enter element {i+1}: "))
    lst.append(x)

print(lst)