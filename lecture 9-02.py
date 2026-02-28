#Two child classes inherit from single parant class - Hierarchical Inheritance

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, name, age, spi):
        super().__init__(name, age)
        self.spi = spi

    def displayinfo(self):
        print(self.name, self.age, self.spi)


class Employee(Person):
    def __init__(self, name, age,salary):
        super().__init__(name, age)
        self.salary = salary

    def displaysalary(self):
        print(self.name, self.salary)


s = Student('1bc', 30, 8)
s.displayinfo()
e = Employee('pqr',30,2000000)
e.displaysalary()

#========================================================================
# child class is derived from multiple parent class

class Person:
    def __init__(self, name):
        self.name = name
    

class WorksFor:
    def __init__(self,salary):
        self.salary = salary

#intern or employee
class Employee(Person,WorksFor):
    def __init__(self,name,salary):
        Person.__init__(self, name)
        WorksFor.__init__(self, salary)

    def display(self):
        print(self.name, self.salary)

e = Employee('abc', 10000)
e.display()
    
#==================================================================================
#Multilevel --> person-->Employee-->Team Leader
class Person:
    def __init__(self, name):
        self.name = name
    
class Employee(Person):
    def __init__(self,name, empid):
        super().__init__(name)
        self.empid = empid
    

class TeamLead(Employee):
    def __init__(self, name, empid, salary):
        super().__init__(name,empid)
        self.salary = salary

    def display(self):
        print(self.name, self.empid, self.salary)

t = TeamLead('abc',101, 100000)
t.display()
#======================================================
from abc import ABC, abstractmethod

class Car(ABC):
    @abstractmethod
    def modelname(self):
        pass

class Mercedes(Car):
    def modelname(self):
        print("This is MercedesBenz EQS")

obj = Mercedes()
obj.modelname()

    