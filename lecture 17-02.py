class Demo:
    def __init__(self, name):
        self.name = name
        print("Constructor called")

    def __del__(self):
        print("Destructor called for", self.name)


d1 = Demo("abc")

del d1   

#=========multiple para/const overloading================#

class Student:
    def __init__(self, name=None, age=None):
        self.name = name
        self.age = age

    def display(self):
        print(self.name, self.age)


s1 = Student()
s2 = Student("abc")
s3 = Student("abc", 25)

s1.display()
s2.display()
s3.display()

#===============Copy==============================#

class Student:
     def __init__(self, name=None, age=None, obj=None):
        if obj is not None:         
            self.name = obj.name
            self.age = obj.age
        else:                      
            self.name = name
            self.age = age


s1 = Student(name = "abc", age = 25)
s2 = Student(obj = s1)     

print(s2.name, s2.age)

#==================Example shallow Deep========================#
import copy

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author   
    def display(self):
        print("Title:", self.title, "| Author:", self.author)


print("------ SHALLOW COPY ------")

book1 = Book("Python Basics", ["abc"])
book2 = copy.copy(book1)   

book2.author[0] = "pqr"

book1.display()
book2.display()

print("Are authors same object?", book1.author is book2.author)


print("\n------ DEEP COPY ------")

book3 = Book("Data Science", ["abc"])
book4 = copy.deepcopy(book3)   

book4.author[0] = "pqr"

book3.display()
book4.display()

print("Are authors same object?", book3.author is book4.author)


#=======Method overloading==================#

class Demo:
    def add(self, a=None, b=None, c=None):
        if a is not None and b is not None and c is not None:
            print("Three args:", a + b + c)
        elif a is not None and b is not None:
            print("Two args:", a + b)
        else:
            print("Invalid arguments")

d = Demo()
d.add(10, 20)
d.add(10, 20, 30)

#===========to handle diff datatypes==================#
from functools import singledispatchmethod

class Demo:

    @singledispatchmethod
    def show(self, arg):
        print("Default:", arg)

    @show.register
    def _(self, arg: int):
        print("Integer:", arg)

    @show.register
    def _(self, arg: str):
        print("String:", arg)

d = Demo()
d.show(10)
d.show("Hello")
