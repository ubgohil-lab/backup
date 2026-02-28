class Student:
    counter = 0 
    def __init__(self, id, name):
        self.id = id
        self.name = name        
        Student.counter +=1  #counter is class variable so 

    def display(self):
        print(self.id, self.name)

    @classmethod
    def counterofstudent(cls):
        print(cls.counter)

p1 = Student(101,'abc')
p2 = Student(102,'pqr')

p1.display()

p2.counterofstudent()
#--------------------------------------------------
class Student:
    def __init__(self, id = 0 , name = ' ', age = 0 ):
        self.id = id
        self.name = name
        self.__age = age

    def display(self):
        print(self.id, self.name, self.__age)

    def setage(self,age):
        self.__age = age

    def getage(self):
        return self.__age

p1 = Student()
p2 = Student(101, 'abc')
p1.display()
print('------------------------------')
p2.setage(26)
p2.getage()
p2.display()

#print(p2.id, p2.name, p2._Student__age)  #trying to direct access the private memebr

class Student:
    collegename = 'bvm engineering'
    def __init__(self, id, name,__age = 0):
        self.id = id
        self.name = name 
        self.__age = __age
    
    @classmethod
    def display(cls):
        print("clgname:",cls.collegename)

    @staticmethod
    def isEligible(age):
        if age >= 18:
            print("eligible")
        else:
            print("not eligible")
  
    def personalinfo(self):
        print(self.id, self.name, self.__age)

p1 = Student(101,'abc')
Student.display()
p1.personalinfo()
p1.isEligible(78)


#---------------------------------------------------------------
class Demo:
    x = 10

d1 = Demo()
Demo.x += 10
d2 = Demo()
print(d1.x)
print(d2.x)
d1.x += 40
print(d1.x)
print(d2.x)

#-------------------------------------------------

class TempTooHigh(Exception):
    pass

class TempTooLow(Exception):
    pass


try:
    temp = float(input("Enter temperature in Celsius: "))
    
    if temp > 50:
        raise TempTooHigh("Temp is too high")
    if temp <20:
        raise TempTooLow("temp is too low ")

except TempTooHigh as e:
    print("Error:",e)

except TempTooLow as e:
    print("Error:", e)


import mypackage

print(mypackage.greet('bvm'))
print(mypackage.add(3,4))
   


