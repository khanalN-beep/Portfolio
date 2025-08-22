
 #single inheritance
# class Parent():
#     surName = "Khanal"
#     def break_fast(self):
#         print("We eat meat")
    
#     def family_surName(self):
#         print(f"Our family surname {self.surName}")

# class Child(Parent):
#     def break_fast(self):
#         print("We eat momo")
    
# c1 = Child()
# c2 = Child()
# print(c1.surName)  
# print(c2.surName)
# c1.break_fast()
# c1.family_surName()


# # Multilevel Inheritance
# class GrandParent:
#     def eye_color(self):
#         print("Eye color is blue")
# class Parent(GrandParent):
#     def hair_color(self):
#         print("Hair color is black")
# class child(Parent):
#     def height(self):
#         print("Child height is 6' 11!")
#     def eye_color(self):
#         print("Eye color is red")
#     def hair_color(self):
#         print("Hair color is blue")

# c1 = child()
# c1.eye_color()
# c1.hair_color()
# c1.height()


# # Multiple Inheritance
# class Father:
#     def cooking(self):
#         print("My father is bad at cooking")

#     def driving(self):
#         print("My father is good at driving")

        
# class Mother:
#     def driving(self):
#         print("My mother is good at driving")

#     def cooking(self):
#         print("My Mother is good at cooking")

# class Child(Mother, Father):
#     pass

# c1 = Child()
# c1.driving()
# c1.cooking()

# class Parent:
#     sir_Name = "Khanal"
#     def land(self):
#         print("I have 300 Ropani land")

# class Child1(Parent):
#     pass
# class Child2(Parent):
#     pass

# child1 = Child1()
# child2 = Child2()
# print(Child1.sir_Name)

# child1.land()
# child2.land()
# print(Child2.sir_Name)


# Super Class
class Parent:
    def lunch():
        print("We eat samosa!")
    
class Child(Parent):
    def lunch(self):
        super().lunch()
        print("We eat momos")

Child1 = Child()
Child1.lunch()




