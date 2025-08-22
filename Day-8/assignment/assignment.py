# 1. Create a class Car with attributes brand and color .
# Create two objects and print their attributes.

class Car:
    def __init__(self ,brand, color):
        self.color = color
        self.brand = brand

car1 = Car(brand = "toyota", color="red")
car2 = Car(brand = "audi" , color="yellow")

print("Car1 brand", car1.brand)
print("Car2 brand", car2.brand)

# print()
# car1 = Car( color="red")
# car2 = Car(color="yellow")

print("Car1 color is:", car1.color)
print("Car2 color is:", car2.color)

# 2. Create a class Student with attribute name .
# Add a method greet() to print: "Hello, I am <name>" .
# Create three students and call their greet() method.
class Student:
    def __init__(self, name):
        self.name = name
        
    def greet(self):
        print(f"Hello, I am {self.name}")

student1 = Student("Nirdesh" )
student2 = Student("Niroj")
student3 = Student("Abhijeet")
print(student1.name)

student1.greet()

student2.greet()
student3.greet()

# 3. Create a class Dog with an attribute name .
# Add a method bark() that prints: "<name> is barking!" .
# Create two dogs and call their method.

class Dog:
    def __init__(self,name):
        self.name = name
    def bark(self):
        print(f"{self.name} is barking!!")

dog1 = Dog("Tom")
dog2 = Dog("Tommy")
# print(dog1)

dog1.bark()
dog2.bark()


# Intermediate
# 1. Create a class BankAccount with attributes account_number and balance=0 .
# Add methods:
# deposit(amount)
# withdraw(amount)
# show_balance()
# Create an account, deposit money, withdraw some, and display the balance.

class BankAccount:
    def __init__(self, account_number, balance = 0 ):
        self.account_number = account_number
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
        print(f"{self.balance} is the current balance after the deposit ")
    def withdraw(self, amount):
        self.balance -= amount
        print(f"{self.balance} is added current balance after the withdraw")
    def show_balance(self):
        print(self.balance)
        print(f"{self.balance} is your current ")

account1 = BankAccount("12345678") # creating account
account1.deposit(1000) 
account1.withdraw(100)
account1.show_balance()


# 2. Create a class Book with:
# Class attribute: category = "Fiction"
# Instance attributes: title , author
# Method: display() to show book details
# Create two books and display their details.
class Book:
    category = "Fiction"
    def __init__(self,title, author):
        self.title = title
        self.author = author
    def display(self):
        print(f"The title of the book is {self.title}")
        print(f"The author of the book is {self.author}")
        print(f"The category of the book is {Book.category}")

book1 = Book(title="Harry Potter", author="JK Rolling")
book1.display()
book2 = Book(title="The dance of the dragons", author="GHRMS")
book2.display()




# 3. Create a class Rectangle with attributes length and width .
# Add methods:
# area()
# perimeter()
# Create two rectangles and print their area and perimeter.

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        area1 = self.length * self.width
        print(f"{area1} is the area of the rectangle")
    
    def perimeter(self):
        perimeter1 = 2 *(self.length + self.width)
        print(f"{perimeter1} is the perimeter of the rectangle")

rectangle1 = Rectangle(12,12)
rectangle1.area()
rectangle1.perimeter()

rectangle2 = Rectangle(10,10)
rectangle2.area()
rectangle2.perimeter() 
        


# 1. Create a class ShoppingCart :
# add_item(item) – adds item to a list
# remove_item(item) – removes item if it exists
# show_cart() – prints the list of items
# Simulate adding, removing, and showing items.

class ShoppingCart:
    def __init__(self, card = []):
        # self.items = items
        self.card = card
    def add_it(self, item):
        self.card.append(*item)
        print(f"{item} is added to the card")
    def remove_file(self, item):
        self.card.remove(item)
        print(f"{item} is removed from the card")
    def show_cart(self):
        print(self.card)
        print(f"{self.card} is the items in the card")

shop1 = ShoppingCart()
shop1.add_it("a")
shop1.remove_file()
shop1.show_cart()

    


        
         














