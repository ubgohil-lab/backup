class Employee:
    def __init__(self, emp_id, emp_name, salary):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.salary = salary

    def display(self):
        print(self.emp_id, self.emp_name,self.salary)

class Demo:
    @staticmethod
    def modifysalry(p1):
        p1.salary += 10000
        p1.display()


p1=Employee(101, 'abc', 1000)
Demo.modifysalry(p1)

d1 = Demo()
d1.modifysalry(p1)


#------------------------------------
class Student:
    def __init__(self):
        self.s_name = 'name'
    
    def display(self):
        print(self.s_name)


    class Dob:
        def __init__(self):
            self.dd = 12
            self.mm = 9
            self.yy = 99

        def display(self):
            print(self.dd, self.mm, self.yy)
        

d1 = Student()
d1.display()
x = Student().Dob()
x.display()



a = bool(input("Enter the value"))
b = bool(input("Enter the value"))


result =  a and b

print(result)    