t1 = (1,2,3)
print(t1)

# t2 = list((1,2,3))
# print(t2)


# t3 = (1,)
# print(t3)

# s = "25CP 401"
# print(list(s))

# print(s.split())

# l = ['A', 'B', 'C']
# print("".join(l))


# list1 = [10,20,30,12]
# list2 = list1.sort()
# print(list1)
# print(list2)

# lights = ['green', 'yellow', 'red']
# sortedlights = sorted(lights)
# print(lights)
# print(sortedlights)


def remove_element(L1, L2):
    for e in L1[:]:
        if e in L2:
            L1.remove(e) 
    return L1

L1 = [1,2,3,4]
L2 = [1,2,5,6]

L3 = remove_element(L1,L2)
print(L3)