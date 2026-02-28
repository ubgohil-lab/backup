#Duck Typing case:

class Duck:
    def talk(self):
        print("Quack Quack")

class Dog:
    def bark(self):
        print("Bow Wow")
    
class Human:
    def talk(self):
        print("Hello hi")

def call_talk(obj):
        if hasattr(obj,'talk'):
            obj.talk()
        elif hasattr(obj, 'bark'):
             obj.bark()
   

x = Duck()
call_talk(x)
x1 = Human()
call_talk(x1)
x2 = Dog()
call_talk(x2)