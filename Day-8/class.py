class House:
    def __init__(self,color):
        # print("inside",self)
        self.color = color
    def ring_the_bell(self):
        print("RINGGG RINGGGG!!!!")

    def change_the_color(self, new_color):
        self.color = new_color


house1 = House("red")
house2 = House("green")
house3 = House("purple")

print("first color", house1)

color_change = house1.change_the_color("yellow")

print("color change", house1.color)



# print(color_change)
# bell = house1.ring_the_bell()
# print("house1 initial color",house1 )

# print("House1 color change",bell)

# del House.house1

# print(house1)
# print(house2)
# print(house3)

# print("house1",house1)
# print("house2",house2)
# print("house3",house3)






















