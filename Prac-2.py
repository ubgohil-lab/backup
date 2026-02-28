a = int(input("Enter cycle time 1: "))
b = int(input("Enter cycle time 2: "))

while b != 0:
    a, b = b, a % b

print("GCD:", a)
