#Copy Constructor#
class Book:
  
    def __init__(self, title, author):
        self.title = title
        self.author = author

   
    def copy(self, other_book):
        self.title = other_book.title
        self.author = other_book.author

   
    def display_info(self):
        print("Title  :", self.title)
        print("Author :", self.author)
        print("------------------")

b1 = Book("Python Programming", "Black book")


b2 = Book("", "")
b2 =b1
b2.copy(b1)

b1.display_info()
b2.display_info()

#==================================================

class Vehicle:
    
    def __init__(self, brand, speed):
        self.__engineNumber = "ENG12345"
        self.Brand = brand
        self._Speed = speed

    def __ShowEngineNumber(self):
        print("Engine Number:", self.__engineNumber)

    def displayEngine(self):
        self.__ShowEngineNumber()

class Car(Vehicle):
    
    def __init__(self, brand, speed, model):
        super().__init__(brand, speed)
        self.Model = model

    def ShowCarDetails(self):
        print("Brand:", self.Brand)
        print("Speed:", self._Speed)
        print("Model:", self.Model)


c1 = Car("Toyota", 120, "Innova")

c1.ShowCarDetails()

print("Accessing Brand:", c1.Brand)

print("Accessing Speed:", c1._Speed)

c1.displayEngine()

#====================================================
class Animal:
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):
    def sound(self):
        super().sound()  
        print("Dog barks") 

d = Dog()
d.sound()