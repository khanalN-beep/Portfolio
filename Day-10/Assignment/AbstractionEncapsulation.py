# # Part 1: Encapsulation
# # Task 1: Basic Encapsulation
# # 1. Create a class BankAccount with:
# # Private attributes: __balance , __account_number
# # Public method to deposit and withdraw money.
# # Add getter and setter for __balance .

# # 2. Test the class by:
# # Depositing money
# # Withdrawing money
# # Printing balance using the getter

# # Goal: Practice private attributes, getters, and setters.

# class BankAccount:

#     def __init__(self, balance, account_number):
#         self.__balance = balance
#         self.__account_number = account_number

#     def deposit(self, money):
#         self.money = money
#         self.__balance += money
#         return self.__balance

#     def withdraw(self, money):
#         self.money = money
#         self.__balance -= money
#         return self.__balance
    
#     def get_balance(self):
#         return self.__balance
    
#     def set_balance(self, new_balance):
#         self.__balance = new_balance
#         return self.__balance
        
# b1 = BankAccount(19000,1293242)
# # print(b1.deposit(1000))
# print(f"The balance after depositing is {b1.deposit(1000)}")
# print(f"The balance after your withdrawal {b1.withdraw(500)}")
# print(f"The total balance is {b1.get_balance()}")
# print(f"The new balance is {b1.set_balance(100000)}")

       



# # Task 2: Encapsulation with Property Decorators
# # 1. Modify BankAccount to use @property and @balance.setter instead of traditional
# # getters and setters.
# # 2. Add a validation: Balance cannot go negative.
# # Goal: Understand Pythonic way of encapsulation.


# class BankAccount:

#     def __init__(self, balance, account_number):
#         self.__balance = balance
#         self.__account_number = account_number
    
#     @property
#     def balance(self): 
#         return self.__balance
    
#     @balance.setter
#     def balance(self, new_balance):
#         self.__balance = new_balance
#         return self.__balance
    
        
# b1 = BankAccount(19000,1293242)
# if b1.balance < 0:
#     print("The balance is in negative")
# else:
#     print(f"The total balance is {b1.balance}")

# b1.balance = 1000000

# if b1.balance < 0:
#     print("The balance is in negative")
# else:
#     print(f"The new balance is {b1.balance}")


# # Task 3: Encapsulation with Real-World Analogy
# # 1. Create a class Car :
# # Private attributes: __fuel_level , __engine_status
# # Public methods: start_engine() , drive() , stop_engine()
# # Driving should decrease fuel level.
# # Goal: Show real-world use case.


# class Car:

#     def __init__(self, fuel_level, engine_status):
#         self.__fuel_level = fuel_level
#         self.__engine_status = engine_status

#     def drive(self, drive):
#         self.drive = drive
#         self.__fuel_level -= drive
        
#     def get_fuel_level(self):
#         return self.__fuel_level

#     def set_fuel_level(self, add_fuel):
#         self.__fuel_level = add_fuel
#         return self.__fuel_level

#     def start_engine(self):
#         pass

#     def stop_engine(self):
#         pass


# c1 = Car(50 , 12)
# print(f"Initial fuel is {c1.get_fuel_level()}") 
# c1.set_fuel_level(80)   
# print(f"After adding fuel is {c1.get_fuel_level()}")


# Part 2: Abstraction
# Task 4: Basic Abstraction with ABC
# 1. Create an abstract class Shape using abc module.
# Abstract methods: area() , perimeter()
# 2. Create classes Rectangle and Circle inheriting from Shape and implement those
# methods.
# # Goal: Learn abstract classes and methods.

# from abc import ABC, abstractmethod
# import math

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

#     @abstractmethod
#     def perimeter(self):
#         pass

# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width

#     def area(self):
#         area = self.length * self.width
#         print(f"The area of the rectangle is {area}")

#     def perimeter(self):
#         perimeter = 2 * (self.length * self.width)
#         print(f"The perimeter of rectangle is {perimeter}")
        

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
    
#     def area(self):
#         area = math.pi * self.radius ** 2
#         print(f"The area of the circle is {area}")

#     def perimeter(self):
#         perimeter = 2 * math.pi * self.radius
#         print(f"The perimeter of circle is {perimeter}")


# a = [Rectangle(10,10), Circle(10)]
# for i in a:
#     i.area()
#     i.perimeter()


# # Task 5: Multiple Abstract Classes
# # 1. Create an abstract class Vehicle with abstract methods start() , stop() , and
# # fuel_type() .
# # 2. Create Car and Bike classes implementing those methods.
# # 3. Instantiate them and demonstrate polymorphism by calling their methods
# # through a list of Vehicle references.
# # Goal: Combine abstraction and polymorphism.
# from abc import ABC, abstractmethod

# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass

#     @abstractmethod
#     def stop(self):
#         pass

#     @abstractmethod
#     def fuel_type(self):
#         pass

# class Car(Vehicle):
#     def start(self):
#         print("start car")
#     def stop(self):
#         print("stop car")
#     def fuel_type(self):
#         print("petrol")

# class Bike(Vehicle):
#     def start(self):
#         print("start bike")
#     def stop(self):
#         print("stop the bike")
#     def fuel_type(self):
#         print("disel")


# a = [Car(), Bike()]
# for i in a:
#     i.start()
#     i.stop()        
#     i.fuel_type()





# # Task 6: Real-World Abstraction Example
# # 1. Imagine a Payment System:
# # Abstract class PaymentGateway with methods authenticate() ,
# # process_payment(amount) , refund(amount) .
# # 2. Implement classes:
# # CreditCardPayment
# # PayPalPayment
# # CryptoPayment
# # 3. Demonstrate how new payment methods can be added without changing
# # existing code (Open/Closed Principle).
# # Goal: Demonstrate how abstraction helps in extensibility.

# from abc import ABC, abstractmethod

# class PaymentGateway:
#     @abstractmethod
#     def authenticate(self):
#         pass

#     @abstractmethod
#     def process_payment(self,amount):
#         self.amount = amount

#     @abstractmethod
#     def refund(self, amount):
#         self.amount = amount


# class CreditCardPayment(PaymentGateway):
#     def authenticate(self):
#         print("Authenticating Credit Card...")

#     def process_payment(self, amount):
#         print(f"Processing credit card payment of {amount}")

#     def refund(self, amount):
#         print(f"Refunding {amount} to credit card")



# class PayPalPayment(PaymentGateway):
#     def authenticate(self):
#         print("Authenticating PayPal account...")

#     def process_payment(self, amount):
#         print(f"Processing PayPal payment of ${amount}")

#     def refund(self, amount):
#         print(f"Refunding ${amount} to PayPal account")


# for i in PaymentGateway:
#     i.authenticate()
#     i.process_payment(100)zz