
# # Public
# class Car:
#     color = "RED"

#     def start(self):
#         print("Starting car")

# car = Car()
# print(car.color)


# # Protected
# class Car:
#     _color = "RED"

#     def _start(self):
#         print("Starting car")

# car = Car()
# print(car._color)

# # Private
# class Car:
#     __color = "RED"

#     def __start(self):
#         print("Starting car")

#     def get_color(self):
#         return self.__color
    
#     def set_color(self, new_color):
#          self.__color = new_color
#          return self.__color



# car = Car()
# # print(car.__color)
# # print(car.__start())
# print(car.get_color())
# print(car.set_color("BlUE"))




# # 
# class Car:
#     __color = "GREEN" 
#     _color = "PINK"
#     color = "RED"
#     def __start(self):
#         print("Starting car")

#     def get_color(self):
#         return self.__color
    
#     def set_color(self, new_color):
#          self.__color = new_color
#          return self.__color



# car = Car()
# print(dir(car))
# # print(car.__color)
# # print(car.__start())
# # print(car.get_color())
# # print(car.set_color("BlUE"))
# print(car._Car__color)



# 
class Car:
    __color = "GREEN" 
    # _color = "PINK"
    # color = "RED"
    def __start(self):
        print("Starting car")

    @property
    def color(self):
        return self.__color
    
    @color.setter
    def color(self, new_color):
        self.__color = new_color
        return self.__color


    # def set_color(self, new_color):
    #      self.__color = new_color
    #      return self.__color

car = Car()
print(car.color)
car.color = "RED"
print(car.color)
