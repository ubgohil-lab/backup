from abc import ABC, abstractmethod

class Restaurant(ABC):

    @abstractmethod
    def prepareFood(self):
        pass

class IndianRestaurant(Restaurant):
    def prepareFood(self):
        print("Preparing Indian food with spices and curry")


class ChineseRestaurant(Restaurant):
    def prepareFood(self):
        print("Preparing Chinese food using wok and sauces")


class ItalianRestaurant(Restaurant):
    def prepareFood(self):
        print("Preparing Italian food with pasta and cheese")

def orderFood(restaurant: Restaurant):
    restaurant.prepareFood()

r1 = IndianRestaurant()
r2 = ChineseRestaurant()
r3 = ItalianRestaurant()

orderFood(r1)
orderFood(r2)
orderFood(r3)
