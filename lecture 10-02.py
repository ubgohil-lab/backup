from abc import ABC, abstractmethod
#interface db 
class Database(ABC):

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def fetch_data(self):
        pass

class OracleDB(Database):

    def connect_(self):
        print("Connected to Oracle Database")

    def fetch_data(self):
        print("Fetching data from Oracle Database")

class MongoDB(Database):

    def connect(self):
        print("Connected to MongoDB")

    def fetch_data(self):
        print("Fetching data from MongoDB")

str = input('Enter db name:')
classname = globals()[str]
x = classname()
#x.connect()
x.fetch_data()


#================================================

#Polymerphism

class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        print("Dog barks")

class Cat(Animal):
    def speak(self):
        print("Cat meows")

str = input('Enter animal name:')
classname = globals()[str]
x = classname()
x.speak()

'''
animal_map = {
    "dog": Dog,
    "cat": Cat
}

choice = input("Enter animal name: ").lower()

if choice in animal_map:
    x = animal_map[choice]()
    x.speak()
else:
    print("Invalid animal")
'''

#=================================================
class Box:
    def __init__(self, weight):
        self.weight = weight

    def __add__(self, other):
        return self.weight + other.weight
    
b1 = Box(5)
b2 = Box(10)

total_weight = b1 + b2
print("Total weight:", total_weight)

