class Demo:
    x  = 10
    @classmethod
    def modify(cls):
        cls.x += 10
p1 = Demo()
p2 = Demo()
p1.modify()
p2.modify()
print(Demo.x)

#-------------------------------------------------------------------------------------------------------
class Bank:
    total_acc = 0

    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.balance = balance
        Bank.total_acc += 1 

    def setage(self, age):
        self.__age = age

    def getage(self):
        return self.__age
    
    def displ(self):
        print(self.acc_no, self.balance, self.__age)

    @staticmethod
    def display():
        print(Bank.total_acc)

p1 = Bank(101, 1000)
p2 = Bank(102, 3000)

p1.display()


class Demo:
    n = 0
    def __init__(self):
        Demo.n += 1

    @staticmethod
    def noOfObject():
        print("no of objects:", Demo.n)

obj1 = Demo()
obj2 = Demo()

obj1.noOfObject()

