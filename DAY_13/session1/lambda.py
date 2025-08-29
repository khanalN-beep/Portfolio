# print([i**2 for i in range(1,10) ])


# def square(x):
#     print(x**2)
# square(2)


# # lambda  arguments: expression
# square =  lambda num: num ** 2
# print(square(2))

# def add(a,b):
#     print(a+b)
# add(2,4)

# add = lambda num1,num2 : num1 +num2
# print(add(2,4))

# def number(x):
#     if x % 2 == 0:
#         print("Even")
#     # if x == 0:
#     #     print("The number is 0")
#     else:
#         print("odd")

# number(3)

# number = lambda num1 : "even " if num1 %2 == 0  else "odd"
# print(number(3))



# def square(x):
#     return x ** 2

# a = list(map(square, [1,2,3,4,5]))
# print(a)


# def add(x,x):

#      return x + x
# x = int(input("ENter the num"))
# x = int(input("ENter the num"))
   
# list= add(x,x)

# res = list(map(add, [x,x]))
# print(res)


# number = map(lambda num1: num1**2 ,[1,2,3,4] )
# print(list(number))

number = [1,2,3,4,5,6,7,8,9,10]
def is_even(number):
    if number % 2 == 0:
        return number 
        
# a = list(filter(is_even, number))
# print(a)

numbers = filter(lambda number: number % 2 == 0 , number)
print(list(numbers))


numbers1 = filter(lambda number: number  if  number %2 == 0 else False , number)
print(list(numbers1))

from functools import reduce
def add(x,y):
    return x + y
result = reduce(add, [1,2] )
print(result)

numbers = [1, 2, 3, 4, 5]
sum_of_numbers = reduce(lambda num1, num2: num1 + num2 , numbers )
print(sum_of_numbers)