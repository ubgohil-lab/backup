#dict

student = {
    'id': 101,
    'name': 'abc',
    'color' : 'blue'
}

print(student.keys())


#fromkeys

ids = ["id", "name", "age"]
student = dict.fromkeys(ids, 0)
print(student)

#print
for k, v in student.items():
    print (k,v)



#update
student.update({'city':'ahmedabad'})
print(student.items())

#userinput
data = {}
for _ in range(int(input("Enter the range:"))):
    data[input("Enter the key")] = input("Enter the value:")

print(data)


#merge
dict1 = {'a': 10, 'b': 20}
dict2 = {'c': 30, 'd': 40}

dict1.update(dict2)

print("Merged Dictionary:", dict1)

dict1 = {'a': 10, 'b': 20}
dict2 = {'c': 30, 'd': 40}


# Merge dictionaries
merged_dict = dict1 | dict2   

# Display result
print("Merged Dictionary:", merged_dict)


def multiple(a, b,c):
    return a * b* c

args = (2, 4, 6)
print(multiple(*args))


nums = [1, 2, 3, 4, 5]
even = list(filter(lambda x: x % 2 == 0, nums))
print(even)


#exceptions
#1
try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    print(a / b)
except ZeroDivisionError:
    print("Division by zero is not allowed")

#2
try:
    print(10 / 2)
except ZeroDivisionError:
    print("Division by zero is not allowed")
else:
    print("Division successful")


#3
try:
    print(10 / 2)
except ZeroDivisionError:
    print("Error")
finally:
    print("Done")


#4
try:
    f = open("e.txt", "r")
    print(f.read())
except FileNotFoundError :
    print("No file exists")
finally:
    print("Execution completed")


