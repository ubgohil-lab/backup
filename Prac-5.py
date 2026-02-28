# string = "hello world \nhello hi"

# print(string) ;  print("Hello CP" ,end ="\n"); print("hello bvm") 

# string = "I " "am " "CP girl"   #multiple ""
# print(string)


# #concate strings 
# greetings = "hello"
# name = "BVM"
# print(greetings + name)


#f string

# a = 10; b = 20
# print(f"the sum of {a} and {b} is {a+b}")
# print("The value of a is %d" % a)


# print('BVM  ' * 5)


# string = "Hello World"
# print(string[0]) #first indexed char
# print(string[-1]) #from last (reversed)
# print(string[1:7]) #slice [start : End] , all char from start but not includeing end
# print(string[3:]) #start is specify but end is not, so it include entire string
# print(string[:7]) #if end is specify but start is not then slice start form 0 but not including end
# print(string[-3:]) #start to entire string
# print(string[:-3]) #start form 0 to end(not including end)
# print(string[::-1]) #reverse a string move one char back
# print(string[::-2])
# print(string[::-3])

# list = [10,20,30]
# print(list)

# # #1. Append operation
# print(list.append(40)) #it changed the value but not return it 
# list.append(50) #append at the end
# print(list) 

# #2.concate list
# hex = [[0,1,2,3],['A','B','C','D']]
 
# print(hex[1] + list)


# list1 = ['hello', 'world','bvm']
# list1.append('CP')
# print(list1)
# list1.append(['UBG', 13])
# print(list1)
# list1.extend(['AI', 'ML'])
# print(list1)
# print(list1[4])
# print(list1[-1])

# list1 = [70, 80, 10, 20, 30,60]

# print(list1*2) #print 2 times

# list1.sort() #sort the array
# print(list1)

# list1.reverse()
# print(list1)

# list1.pop()
# print(list1)

# list1.pop(2) #pop index number
# print(list1)

#strings are immutable

# string = "hello bvm"

# string[6:8] = "hi"

#Lists are mutable 
# list1 = [11,12,13,14,15] 

# list1[3:4] = [1,2]  #index 3 is 14 so it will replaced by 1,2

# print(list1)

#tuple
t1 = 1,2,3,4
print(type(t1))

t2 = t1[:2]
print(t2)

t3 = (1,)
print(t3)

t4 = (1,2,3,4,5,6,7)
print(t4)
print(2 in t4)

nest = ((1,2,3),('A','B'), 'pqr')
print(nest)