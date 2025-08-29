# # Lambda Functions (2 Questions)
# # 1. Write a lambda function to calculate the cube of a given number. Test it with
# # numbers from 1 to 5.

x = map(lambda number: number ** 3, range(1,6))
print(list(x))

# 2. Create a lambda function that checks if a given string is a palindrome (reads
# the same backward as forward).'

y = map(lambda word:"Is palindrome" if word == word[::-1] else "The word is not a palindrome" , ["mom", "dad", "sister"])
print(list(y))

# def is_palindrome(word):
#     if word == word[::-1]:
#         print("True")
#     else:
#         print("False")

# is_palindrome("mom")


# 1. Use map() with a lambda to convert a list of temperatures in Celsius to
# Fahrenheit.(Formula: F = (C × 9/5) + 32)

y = map(lambda c: (c * 9/5) + 32 , [35,36,37,38])
print(list(y))

# def cal_f(c):
#     f = (c * 9/5) + 32
#     return f
# print(cal_f(39))


# 2. Given a list of strings, use map() with a lambda to return the length of each
# string.

list1 = ["mom",'dad', 'brother', 'sister']
y = map(lambda word: len(word), list1)
print(list(y))


# Reduce Function (2 Questions)
# 1. Use reduce() with a lambda to find the product of all numbers in a given list.

from functools import reduce
y = reduce(lambda num1,num2: num1*num2, range(1,6))
print(y)

# 2. Write a program using reduce() to find the longest word from a list of words.
list2 = ["mom",'dad', 'brother', 'sister']
y = reduce(lambda word1, word2: word1 if len(word1) > len(word2) else word2, list2 )
print(y)

# Filter Function (2 Questions)
# 1. Use filter() with a lambda to extract all even numbers from a list.

y =filter(lambda word1: word1 if word1 % 2 == 0 else None, range(5))
print(list(y))


# 2. From a list of words, use filter() with a lambda to return only the words that
# start with the letter "A".
words = ["Mom",'Dad', 'Brother', 'Sister', "Amanda"]
y = filter(lambda word: word if  word[0] == "A" else None, words)
print(list(y))


# 1. Given a list of numbers, use a combination of map() and filter() to square only
# the even numbers.
y = list(filter(lambda num: num if num%2==0 else None, range(7)))
print(y)
z = map(lambda num: num*num ,y)
print(list(z))


# 2. From a list of integers, use filter() to find all positive numbers, then use reduce()
# to calculate their sum.
from functools import reduce
x = list(filter(lambda num :num if num > 0 else None , range(-9,5)))
print(x)
y = reduce(lambda num1,num2: num1 + num2, x)
print(y)


# 3. Create a program that takes a list of words, filters out the words with length
# less than 4, and then converts the remaining words to uppercase using map()

list3 = ["mom",'dad', 'brother', 'sister']
x = list(filter(lambda word: word if len(word)<4 else None , list3 ))
print(x)
y = list(map(lambda word: word.upper(), x))
print(y)

# 4. Use map() and reduce() together to calculate the sum of cubes of all odd
# numbers in a given list.
from functools import reduce
x = list(filter(lambda num: num if num % 2 != 0 else None, range(10)))
print(x)
x = list(map(lambda num: num ** 3, x))
print(x)
x = reduce(lambda num1,num2: num1 + num2, x)
print(x)


# 5. Given a list of sentences, use map() to split them into words, then use reduce()
# to count the total number of words.

list1=["hello my name is Nirdesh Khanal", "I live in Samakhushi", "I am 19 years old" ]
y = list(map(lambda word: len(word.split()), list1))
print(y)
z = reduce(lambda a,b: a + b, y)
print(z)

