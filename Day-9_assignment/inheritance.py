# Part 1 – Basic Inheritance (Warm-up)

# 1. Single Inheritance Example
# Create a Vehicle class with attributes brand and speed and a method move() .
# Inherit it in a Car class, add an attribute num_doors , and method honk() .
# Task: Instantiate Car and call both parent and child methods.


class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def move(self):
        print("The Car is moving.")

class Car(Vehicle):
    def __init__(self, num_door):
        self.num_door = num_door
    def honk(self):
        print("Car's horn is ringing")


c1 = Car(12)
c2 = Car(2)
c1.brand = "Toyota"
c1.speed = "120km/hr"
print(f" The brand is {c1.brand} and speed is {c1.speed}")
c1.move()
c1.honk()



# # 2. Modify Parent Property
# # Add a method in Car to change brand (inherited attribute).
# # Task: Update the brand from the child and show the change.

class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def move(self):
        print("The Car is moving.")
    

class Car(Vehicle):
    def __init__(self, num_door):
        self.num_door = num_door
    def honk(self):
        print("Car's horn is ringing")
    def changed_brand(self, changed_brand):
        self.changed_brand = changed_brand
        self.brand = self.changed_brand
        print(f"The new brand is {self.changed_brand}")


c1 = Car(12)
c2 = Car(2)
c1.brand = "Toyota"
c1.speed = "120km/hr"
print(f" The brand is {c1.brand} and speed is {c1.speed}")
c1.move()
c1.honk()
c1.changed_brand("Honda")


# Part 2 – Using super()
# 1. Add an __init__() method in Vehicle with brand and speed .
# 2. Add Car with its own __init__() using super() to call Vehicle 's constructor.
# 3. Task: Extend it to ElectricCar with battery capacity. Show constructor chaining.

class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

class Car(Vehicle):
    def __init__(self,brand,speed):
        super().__init__(brand, speed)
        print("Car constructor is called for ", self.brand)


class ElectricCar(Car):
    def __init__(self, brand , speed, battery_capacity):
        super().__init__(brand, speed)
        self.battery_capacity = battery_capacity
        print("The Electric car battery capacity is", self.battery_capacity)

c2 = ElectricCar("toyota", "200km/hr", "1000Mw")




# Part 3 – Method Overriding
# 1. Override the move() method in Car to show: "Car is moving at X km/h" .
# 2. Keep the original behavior in some cases using super().move() .
# 3. Task: Demonstrate both overridden and original methods.

class Vehicle:
    def move(self):
        print("The vehicle is moving at 10 km/hr")

class Car(Vehicle):
    def move(self):
        super().move()
        print("The car is moving at X km/hr ")

c1 = Car()
c1.move()


# Part 4 – Multiple Inheritance
# 1. Create a GPS class with method show_location() .
# 2. Make a SmartCar that inherits from both Car and GPS .
# 3. Task: Show how the method resolution order (MRO) works.

class Car:
    def show_location(self):
        print("The location of the car is 127")

class GPS:
    def show_location(self):
        print("The location is XXXX")

class SmartCar(Car, GPS):
    pass


S1 = SmartCar()
S1.show_location() # Here Car is printed before GPS , despite GPS being the child component because of the position between both of the in the parameter.



# Part 5 – Multilevel Inheritance
# 1. Vehicle → Car → SportsCar
# 2. Add unique methods for each class.
# 3. Task: Instantiate SportsCar and access methods from all levels.


class Vehicle:
    def wheel(self):
        print("vehicle have wheel")
    
class Car(Vehicle):
    def color(self):
        print("The color is red")

class SportsCar(Car):
    pass 

Scar1 = SportsCar()
Scar1.color()
Scar1.wheel()



# Part 6 – Hierarchical Inheritance
# 1. Vehicle as parent, Bike and Truck as children.
# 2. Add different attributes for each child.
# 3. Task: Demonstrate each child's unique behavior.

class Vehicle:
    name = 'Toyota'
class Bike(Vehicle):
    model = "yamaha"
class Truck(Vehicle):
    model = ""

v1 = Bike()
v2 = Truck()

print(f"The name of the Bike is {v1.name}")
print(f"The name of the truck is {v2.name}")


# another step
class Vehicle:
    def __init__(self,name):
        self.name = name
        print(f"The name is {self.name}")

class Bike(Vehicle):
    def __init__(self,name, model):
        super().__init__(name)
        self.model = model
        print(f"The model of the bike is {self.model}")

class Truck (Vehicle):
    def __init__(self,name, label):
        self.label = label
        super().__init__(name)
        print(f"The label of the truck is {self.label}")
        

# c2 = Bike("Toyota", "honda")
v1 = Bike("Toyota", "Honda")
v2 = Truck("Toyota", "scl093")




# Part 7 – Real-World Mini Project
# Theme: Zoo Management System
# Animal (Parent) → attributes: name , age , species ; method: eat()
# Lion (Child) → method: roar()
# Elephant (Child) → method: spray_water()
# ZooKeeper (Independent class) → feeds animals
# Task:
# 1. Create multiple animals.
# 2. Feed them using the ZooKeeper class.
# 3. Add another layer (e.g., WildLion inherits from Lion ) and override behavior.


class Animal:
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species
    def eat(self):
        print("The Animal eat the food")

class ZooKeeper:
    def feed(self):
        print(f"The zookeeper is feeding the {self.name} to ")

class Lion(Animal, ZooKeeper):
    def __init__(self, name, age, species):
        super().__init__(name, age, species)    
        print(f"This is {self.name} , it is {self.age} years old. It belongs to {self.species} ")

    def roar(self):
        print("The lion is roaring")
class WildLion(Lion):
    def roar(self):
        print(f"{self.name} is roaring")
        
        
class Elephant(Animal, ZooKeeper):
    def __init__(self, name, age, species):
        super().__init__(name, age, species)
        print(f"This is {self.name}, it is {self.age} years old. It belongs to {self.species} ")

    def spray_water():
        print("The Elephant is spraying water")

        
l1 = Lion("laika", "12", "African")
l1.feed()
wl1 = WildLion("Leo","10", "Bangal")
wl1.roar()
        




# # Theme: Library Management System
# # Book (Parent) → attributes: title, author, year; method: display_info()
# # EBook (Child) → method: download()
# # PrintedBook (Child) → method: borrow()
# # Librarian (Independent class) → issues and returns books.
# # Tasks:
# # Create multiple books (both EBook and PrintedBook).
# # Use the Librarian class to manage borrowing and returning books.
# # Add another layer: e.g., RareBook (inherits from PrintedBook) and override borrow() to restrict borrowing (e.g., "This book can only be read inside the library").

# class Librarian:
#     def issue(self):
#         print("Librarian issues the book")

#     def return_books(self):
#         print("Librarian returns the book")

# class Book:
#     def __init__(self, title, author, year):
#         self.title = title
#         self.author = author
#         self.year = year
    
#     def display_info(self):
#         print("To display the infos related to the books")


# class EBook(Book):
#     def download(self):
#         print("Download the e-book")

# class PrintedBook(Book):
#     def borrow(self):
#         print("Borrowing the book")

# b1 = EBook()
# b1.display_info()