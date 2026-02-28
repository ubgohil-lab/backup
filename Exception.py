try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed")

except ValueError:
    print("Error: Please enter valid integers")

else:
    print("Calculation successful")

finally:
    print("Program execution completed")

try:
    x = int(input("Enter a number: "))
    print(10 / x)

except (ZeroDivisionError, ValueError):
    print("Invalid input or division by zero")


age = int(input("Enter age: "))

try:
    if age < 18:
        raise ValueError("Age must be 18 or above")
    print("Eligible")

except ValueError as e:
    print(e)

filename = input("Enter the filename to read: ")

try:
    file = open("employee.txt", "r")
    print("\nFile content:")
    for line in file:
        print(line, end="")

except FileNotFoundError:
    print("Error: File not found! Please check the filename.")

except PermissionError:
    print("Error: You do not have permission to read this file.")

except IOError as e:
    print("Error: File cannot be read due to I/O error.", e)

finally:
    try:
        file.close()
        print("\nFile closed successfully.")
    except NameError:
        # file was never opened
        pass

#=================================================================================
#===============================================================================
# Custom exceptions
class TemperatureTooHighError(Exception):
    pass

class TemperatureTooLowError(Exception):
    pass

try:
    temp = float(input("Enter temperature in Celsius: "))
    
    if temp > 50:
        raise TemperatureTooHighError("Temperature is too high! Danger!")
    elif temp < -10:
        raise TemperatureTooLowError("Temperature is too low! Danger!")
    else:
        print(f"Temperature {temp}°C is normal.")

except TemperatureTooHighError as e:
    print("Error:", e)

except TemperatureTooLowError as e:
    print("Error:", e)

except ValueError:
    print("Invalid input! Please enter a numeric value.")
