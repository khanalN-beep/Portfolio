# def add(*args, **kwargs):
#     return sum(args ) + sum(kwargs.values()) 

# print(add(5,6))
# print(add(5,6,7, d=6))


# def add(a, b , c = 0):
#     return a + b + c
# print(add(5,6))
# print(add(5,6,7))

# def add(*r, **d):
#     print(sum(r) + sum(d.values())) 


# add(1,2,3,4)
# add(2,3,4,5,b=5)


class Dog:
    def speak(self):
        print( "Bark")
    
class Cat:
    def speak(self):
        print("Meow")
    
class Parrot:
    def speak(self):
        print("sound")
    
animals = [Dog(), Cat(), Parrot()]
for animal in animals:
    animal.speak()


