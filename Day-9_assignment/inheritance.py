# Part 1 – Basic Inheritance (Warm-up)

# 1. Single Inheritance Example
# Create a Vehicle class with attributes brand and speed and a method move() .
# Inherit it in a Car class, add an attribute num_doors , and method honk() .
# Task: Instantiate Car and call both parent and child methods.

class  Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

        def move(self):
            print("The Car is moving.")