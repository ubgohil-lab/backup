'''
1.
An application has:
User class
Seller and Customer both derived from User
PremiumCustomer further derived from Customer

Task:
Which inheritance structure fits best here? Explain.

2.
Different restaurants prepare food differently, 
but the system should call a common method prepareFood().

Task:
Explain how abstraction helps hide implementation details 
from the user.

3. Interface

Create an interface PaymentMethod 
with method pay(amount).

Implement:

CreditCardPayment
UPIPayment

Write client code to process payment using 
the interface.

4. Poly

Create a base class Shape 
with method area().

Implement:
Rectangle
Circle

Write a function calculate_area(shape) 
that works for all shapes.


'''
#-----------------------------------------------------
class Student:
    def setid(self,id):
        self.id = id

    def setname(self, name):
        self.name = name

    def getid(self):
        return self.id
    
    def getname(self):
        return self.name
    
s = Student()
s.setid(100)
s.setname('Urvashi')
print(s.getid())
print(s.getname())

#------------------------------------------------------
class Person:
    def __init__(self,name):
        self.name = name

class work:
    def __init__(self,branch):
        self.branch = branch

    def imwork(self):
        print("i am work")


    def iamperson(self):
        print("i am person")

class Employee(Person,work):

    def __init__(self, name, branch, salary):
        Person.__init__(self, name)
        work.__init__(self, branch)

        self.salary = salary

    def iamemployye(self):
        print("I am employee")

e = Employee('abc','pqr',1000)
e.iamperson()
e.imwork()

#=====================================
from abc import ABC, abstractmethod

class PaymentMethod(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class CreditCardPayment(PaymentMethod):

    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")

class UPIPayment(PaymentMethod):

    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")

str= input('Enter')
classname = globals()[str]
x = classname()
x.pay(4000)
