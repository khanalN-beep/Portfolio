# Import this module into another file and use its functions.
import math_utils

x = 10
y = 5

sum_result = math_utils.add(x, y)
diff_result = math_utils.sub(x, y)

print("Sum:", sum_result)
print("Difference:", diff_result)


# is_palindrome(word) → checks if word is palindrome
# reverse(word) → returns reversed string

import string_utils
x = "rotator"
y = "Ryder"

if x == string_utils.is_palindrome:
    print(f"{x} is a Palindrome")
else:
    print(f"{x} is not a Palindrome")

print(string_utils.reverse("Nirdesh"))

# 3. Create a module geometry.py that contains functions to calculate:
# Area of a circle
# Perimeter of a rectangle
# Use it inside another script.

import geometry
r = 12
l = 8
w = 6

print(geometry.cal_area(r))
print(geometry.cal_perimeter(l, w))


# Import and call it in another script.
import greetings
x = "Nirdesh"

greetings.say_hello(x)


from Shape import circle,rectangle
r = 7
print(circle.calculate_area(r))
print(circle.calculate_circumference(r))

l = 9
b = 8
print(rectangle.cal_area(l,b))
print(rectangle.cal_circum(l,b))


