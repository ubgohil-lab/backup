#case is if i declared variable a as private member 
# and i want to access it from outside of class 

class Demo:
    def __init__(self, __a, b):
        self.__a = 3000
        self.b = b

d = Demo(200,500)
print(d._Demo__a)

d.__a = 400 
print(d.__a)
print(d.b)
print(d._Demo__a)

'''
Because Python uses name mangling. 
The private variable __a becomes _Demo__a. 
Assigning d.__a creates a new instance variable instead of modifying the mangled one.
'''

class Demo:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def copyconst(cls, obj):
        return cls(obj.name, obj.age)


d1 = Demo('abc', 30)

d2 = Demo.copyconst(d1)

print(d2.name, d2.age)



