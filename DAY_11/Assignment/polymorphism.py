# Polymorphism Tasks

# Part 1 – Basic Polymorphism
# 1. Function Polymorphism with Built-in Functions
# Use the len() function on a string, list, tuple, and dictionary.
# Observe how the same function works differently for different data types.

a = [1,2,3,4,5]
b = ""
c = (1,2,3,4,)
d = {"name": "nirdesh", "age":19}

print(len(a))
print(len(b))
print(len(c))
print(len(d))


# 2. Operator Polymorphism
# Demonstrate the + operator working for:
# Strings (concatenation)
# Lists (concatenation)
# Numbers (addition)

def add(a,b):
    return a+b

print(add(1,3))
print(add("abcd","efg"))
print(add([1,2,3,4,5],[2,3,4,5]))



# 3. Write a function display(item)
# Pass different data types ( int , str , list , dict ) and print them.
# Show how the same function name works for multiple types.

def display(items):
    print(items)

a = "1234Apple"
b = 12345
c = [1,2,3,4,5,6,7,8,9,0]
d = {"name": "ram", "age": 30}

display(a)
display(b)
display(c)  
display(d)


# Part 2 – Polymorphism with Classes
# 1. Common Method Polymorphism
# Create two classes: Dog and Cat .
# Both should have a method sound() returning "Bark" and "Meow"
# respectively.
# Write a function that takes an animal object and calls sound() .

class Dog:
    def sound(self):
        print("Bark")


class Cat:
    def sound(self):
        print("Meow")

animals = [Dog(), Cat()]
for animal in animals:
    animal.sound()

# 2. Polymorphism in Inheritance (Method Overriding)
# Create a class Shape with a method area() .
# Inherit classes Square and Circle from it and override the area() method.
import math
class Shape:
    def area(self):
        pass
        
class Square(Shape):
    def __init__(self, length):
        self.length = length

    def area(self):
        area = self.length * self.length
        print(f"The area of the square is {area}")
    
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self,):
        area = math.pi * self.radius ** 2
        print(f"The area of the circle is {area}")

a = [Square(10), Circle(8)]
for i in a:
    i.area()


# Part 3 – Advanced Polymorphism
# 1. Method Overloading (Pythonic Way)
# Create a class Calculator with a method add() .
# Make it accept:
# Two arguments → add two numbers
# Three arguments → add three numbers
# Handle it using default parameters or args .

class Calculator:
    def add(self,a,b, c = 0):
        s = a + b + c
        print(f"The sum of these numbers is {s}")

c1 = Calculator()
c1.add(1,2)
c1.add(1,2,3)

# or

class Calculator:
    def add(self, *a):
        s = sum(a)
        print(f"The sum of the numbers is {s}")

c2 = Calculator()
c2.add(1,2,3,5)
c2.add(2,3,4,5,6,7,8)

# 2. Duck Typing Polymorphism
# Create two classes: Car and Bike , both with a method start() .
# Write a function start_vehicle(vehicle) that calls vehicle.start() without checking its
# type.

class Car:
    def start(self):
        print("Car Started")

class Bike:
    def start(self):
        print("Bike Started")

def start_vehicle(vehicle):
    vehicle.start()

v1 = Car()
v2 = Bike()

start_vehicle(v1)
start_vehicle(v2)

# 3. Abstract Class Polymorphism
# Use abc module to create an abstract class Payment with a method
# process_payment() .
# Implement classes: CreditCardPayment , PayPalPayment , and CryptoPayment
# overriding process_payment() .
# Iterate over them in a list and call process_payment().

from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def process_payment(self):
        pass

class CreditCardPayment(Payment):
        def process_payment(self):
            print("This is credit card payment")

class PayPalPayment(Payment):
    def process_payment(self):
        print("This is paypal payment")


class CryptoPayment(Payment):
    def process_payment(self):
        print("This is crypto payment")


a =[CreditCardPayment(), PayPalPayment(), CryptoPayment()]
for i in a:
    i.process_payment()


# Part 4 – Tricky/Real-world Scenario
# 1. File Handler Polymorphism
# Create classes: TextFileHandler , JSONFileHandler , CSVFileHandler .
# Each should have methods: read() and write() .
# Demonstrate how the same method name performs different tasks based
# on the object type.


class TextFileHandler:
    def read(self):
        print("reading text file")
    
    def write(self):
        print("writing text file")

class JSONFileHandler:
    def read(self):
        print("read json file")

    def write(self):
        print("writing json file")

class CSVFileHandler:
    def read(self):
        print("read csv file")

    def write(self):
        print("writing csv file")

a = [TextFileHandler(), JSONFileHandler(), CSVFileHandler()]
for i in a:
    i.read()
    i.write()

    
import json
import csv

class TextFileHandler:
    def read(self,):
        with open ("data.txt","r") as f:
            f_content = f.read()
            print(f_content)
    
    def write(self):
        with open ("data.txt", "w") as f:
            f.write("Python is very good !!")

data = {"name": "ram", "age": 20, "address": "ktm"}

class JSONFileHandler:
    def read(self):
        with open ("a.json", "r") as a:
            a_content = a.read()
            print(a_content)

    def write(self):
        with open ("a.json", "w") as a:
            pass
          
header = ["ID", "Name", "Department"]
data2 = [{1, 'Rajesh', 'IT'}]


class CSVFileHandler:
    def read(self):
        with open("file.csv", "r") as x:
            x_content = x.read()
            print(x_content)
        
    def write(self):
        with open ("file.csv", "w") as x:
            writer = csv.writer(x)
            writer.writerow(header)
            writer.writerows(data2)
            

a = [TextFileHandler(), JSONFileHandler(), CSVFileHandler()]
for i in a:
    i.read()
    i.write()



# 2. Custom Operator Overloading
# Create a class Vector(x, y) .
# Overload the + operator to add two vectors.
# Overload the operator to scale the vector with a number.
class Vector:
    def sum(self, a=[], b=[]):
        x = []
        for i,j in zip(a,b):
            x.append(i+j) 
        print(x)


c1 = Vector()
c1.sum([1, 2, 3], [4, 5, 6])   

