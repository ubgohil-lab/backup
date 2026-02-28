'''
1.
An application has:
User class
Seller and Customer both derived from User
PremiumCustomer further derived from Customer

Task:
Which inheritance structure fits best here? Explain.
'''

class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def showUser(self):
        print("User Name:", self.name)
        print("Email:", self.email)


class Seller(User):
    def __init__(self, name, email, shop_name):
        super().__init__(name, email)
        self.shop_name = shop_name

    def showSeller(self):
        print("Seller Shop:", self.shop_name)


class Customer(User):
    def __init__(self, name, email):
        super().__init__(name, email)

    def showCustomer(self):
        print("Customer access granted")


class PremiumCustomer(Customer):
    def __init__(self, name, email, membership):
        super().__init__(name, email)
        self.membership = membership

    def showPremium(self):
        print("Membership Type:", self.membership)


s = Seller("abc", "abc@gmail.com", "abc Store")
s.showUser()
s.showSeller()

print()

p = PremiumCustomer("pqr", "pqr@gmail.com", "pqr Store")
p.showUser()
p.showCustomer()
p.showPremium()
