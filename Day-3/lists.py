#Create a list1 of 5 favorite movies.
movies = ["Superman", "The Godfather", "The Dark Knight", "Batman", "Spiderman"]
print(movies)

#Create a list1 with mixed data types ( int , str , float , bool ).
mixed_list1s = [1,2,"Nirdesh", True, 0.5]
print(mixed_list1s)

#Create a nested list1 (list1 inside another list1).
nested_list1s = [["Nirdesh", "Khanal"], [1, 2, 3, [True, False]], "Nepal"]
print(nested_list1s)

list1 = [1, "abc", False,2 , 3,  True ,314, [1,2,3]]
print(list1[0]) #Accessing the first element in the list1s

print(list1[-1]) #Accessing the last element in the list1s

print(list1[-2]) #Accessing the second last element in the list1s

x = len(list1) // 2 #Calculating the middle index of the list1
print(list1[x])

# 8. Print the first 3 elements of a list1 using slicing.
my_list1 = [1,2,3,4,5,6]
print(my_list1[0:3])

# 9. Print the last 3 elements of a list1 using slicing.
list1 = [1,2,3,4,5,6]
print(list1[-3:])

list1 = [1,2,3,4,5,6]
print(list1[::-1])#reverse the string using slicing
list1[1] = 'Python' #Replace the second element with "Python"
print(list1)
list1[-2:] = "Done", "Finish" #Replace the last two elements with the given values
print(list1)

a = ["apple","Banana", "cherry"]
b = ["mango", "Orange", "grapes"]
print(a+b) #Concatenate two list1s
repeat_list1 = a *3
print(repeat_list1)#Repeat the list1 three times


fruits = ["banana","cherry", "mango", "berry"]
if "apple" in fruits:
    print("apple is in the list1")
else:
    print("apple is not in the list1")



#   WORKING WITH list1 mETHOD    
numbers = [5, 2, 9, 1, 5, 6]
fruits = ["apple", "banana", "cherry"]

fruits.append("orange") #add fruit at the end 
print(fruits)
fruits.insert(1, "kiwi") #insert fruit at index 1
print(fruits)
fruits.remove("banana") #remove banana from the list1
print(fruits)
numbers.pop() #remove the last element from the list1
print(numbers)
fruits.clear() #clear the list1
print(fruits)
numbers.sort() #sort the list1 in ascending order
print(numbers)
numbers.sort(reverse=True) #sort the list1 in descending order
print(numbers)

fruits = ["Apple", "Banana", "Cherry", "Berry"]
fruits.reverse() #reverse the list1
# fruits[::-2]
print(fruits)
fruits.sort() #sort the list1 in ascending order
print(fruits)
s = numbers.count(5) #count the number of 5 in the list1
print(s)
 
x = fruits.index("Banana") #find the index of Banana in the list1
print(x)
y = fruits.index("Cherry") #find the index of cherry in the list
print(y)

import copy 
a = copy.copy(numbers) #copy the list1 using shallow copy
a[1] = 99
print(a)
print(numbers) #no change



#Create a list1 of 10 numbers and get the maximum value using max() .
numbers = [5, 2, 9, 1, 5, 6, 4, 4, 5, 100 ]
max = max(numbers) #find the maximum value from the list1
print(max)
nim1 = min(numbers) #find the minimum value from the list1
print(min)
sum1 = sum(numbers) #find the sum of values in the list1
print(sum)

list11 = [True, "abcd", 12, 12.45, True]
check = all(list1) #check if all elements in the list1 are true
print(check)
check = any(list1) #check if any element in the list1 is true
print(check)
length = len(list1) #find the length of the list1
print(length)


word = "apple"
list11  = list(word) #convert the string to list
print(list11) 

numbers = [1, 2, 3, 4, 5]
numbers = list(range(1, 5))
print(numbers)


#Assignment 1 – Integers & Floats (Full Day)
age = 19
print("My age is", age)

item = 13.6
print("The price of item is", item)

a = 10
b = 2

print(a+b)
print(a-b)
print(a*b)
print(a/b)

int1 = 24
int2 = 12

print(int1/int2) #integer division
print(int1//int2) #floor division
print(int1%int2) #remainder of division2


x = 12
y = 3.5
print("The result is ",x*y)
print(type(x))

# Write a program to convert temperature from Celsius to Fahrenheit.
celcius = float(input("Enter the temprature in celcius: "))
f = celcius * 9/5 + 32
print("The temprature is", f)

Fahrenheit = float(input("Enter the temprature in Fahrenheit: "))
celcius = (Fahrenheit - 32) * 5/9
print("The temprature is", celcius)


#Given a circle’s radius, calculate area and circumference.
radius  = float(input("Enter the radius of the circle:"))

area = 22/7 * radius ** 2
circumference = 2 * 22/7 *radius

print("The area of the circle is", area)
print("The circumference of the circle is", circumference)

# 3. Use abs() to find the absolute difference between two numbers.
a = 1
b = 2
sum1 = abs(a-b) #gives exact value
print(sum)

p = 3.14159
print(round(p,2)) #rounds to 2 decimal places   
print(round(p))

# Show the effect of floor division with:
# Two positive integers
# Two negative integers
# A positive and a negative integer
a = 60
b = 20
print(a//b)
x = -40
y = 10
print(x//y)
print(x//b)


#Type Casting & Built-ins
value = float(input("Enter a number:"))

integer = int(value) #Convert a float to an integer.
print("Converted", integer)

#Convert a string "25.5" to a float and add 10 to it.
x ='25.5'
x = (float(x))
print(x+10)

# # Use max() and min() to find the largest and smallest of three numbers.
# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the first number: "))
# num3 = int(input("Enter the first number: "))
# largest = max(num1, num2, num3)
# smallest = min(num1, num2, num3)

# print("This is the largest number:", largest)
# print("This is the smallest number:", smallest)

# #Use sum() to add a list of integers
# #Use sum() to add a list of integers
# numbers1 = [10, 20, 30, 40, 50]
# total1 = sum(numbers1)
# print("Sum of the list:", total1)

#Generate a random integer between 1 and 100 (use random.randint() ).   
import random
print(random.randint(1, 100))


# Calculate if the number is odd or even 
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"The number {num} is Even.")
else:
    print(f"The number {num} is Odd.")


# Convert seconds into hours, minutes, and seconds

total_seconds = int(input("Enter total seconds: "))

hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60

print(f"{hours} hours, {minutes} minutes, {seconds} seconds")