# 1. Write a function greet(name) that takes a person’s name and prints "Hello, <name>!" .
def greet(name):
    print(f"Hello, {name}")
greet("Nirdesh")


# 2. Create a function add_numbers(a, b) that returns the sum of two numbers.
def add_numbers(a,b):
    return a+b
print(add_numbers(5,6))


# 3. Define a function is_even(num) that returns True if the number is even, otherwise False .
def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False
print(is_even(81))

# 4. Write a function factorial(n) that returns the factorial of a given number using a loop.


def factorial(num):
    fact = 1
    for i in range(1,num+1):
        fact *= i
    return fact
print(factorial(10)) 

# 5. Create a function convert_to_celsius(fahrenheit) that converts Fahrenheit to Celsius.
def to_celsius(fahrenheit):

    Celsius = (fahrenheit - 32 ) / 1.8
    return Celsius
print(to_celsius(97))

# Part B – Parameters & Return (5 Questions)?
# 1. Write a function calculate_area(length, width=5) that calculates the area of a rectangle (use default argument for width).
def calculate_area(length, width = 5):
    area = length * width
    return area
print(calculate_area(12))

# 2. Define a function power(base, exponent=2) that returns base raised to the power of exponent (default square).
def power(base, exponent = 2):
    ans = base ** exponent
    return ans
print(power(8))

# 3. Write a function count_vowels(word) that returns the number of vowels in a string.
def count_vowels(word):
    vowel = "aeiouAEIOU"
    vowel_count = 0
    for i in word:
      if i in vowel:
          vowel_count+=1 
    return vowel_count
print(count_vowels("nirdesh"))

# 4. Create a function reverse_string(s) that returns the reversed version of the string.
def reverse_string(s):
    a = s[::-1]
    # a = reversed(s)
    return a
print(reverse_string("Nirdesh"))


# 5. Write a function max_of_three(a, b, c) that returns the largest of three numbers.
def max_of_three(a,b,c):
    if a > b:
        return a
    if b>c:
        return b
    if c>a:
        return c
print(max_of_three(4,5,6))


# 1. Write a function sum_all(*numbers) that returns the sum of all numbers passed.
def sum_all(*numbers):
    sum1 = sum(numbers)
    return sum1
print(sum_all(2,3,4,5))

# 2. Create a function multiply_all(*numbers) that multiplies all numbers passed.
def multiply_all(*numbers):
    a = 1
    for num in numbers:
        a *= num
    return a
print(multiply_all(2,3,4))


# 3. Write a function print_details(**info) that accepts name, age, and city as keyword arguments and prints them.
def print_details(**info):
    if "name" in info:
        print(f"name : {info["name"]}")
    if "age" in info:
        print(f"age : {info["age"]}")
    if "city" in info:
        print(f"city: {info["city"]}")
print_details(name="Nirdesh", age=19, city="Kathmandu")

# 4. Create a function describe_pet(animal, **details) that prints details about the pet.
def describe_pet(animal, **details):
     print(f"Animal: {animal}, details: {details}")
     return details
describe_pet("cat", name="Kitty", color="white", age=2)


# 5. Write a function average(*numbers) that returns the average of given numbers.
def average(*numbers):
    avg = sum(numbers)/2
    return avg
print(int(average(1,2,3,4)))

# Part D – Advanced (5 Questions)
# 1. Create a function palindrome_check(word) that returns True if the word is a palindrome.
def palindrome_check(word):
    if word == word[::-1]:
        return True
    else:
        return False
print(palindrome_check("mom"))

# 2. Write a function unique_elements(lst) that returns a list of unique elements without using set() .
def unique_elements(lst):
    unique_list = []
    for item in lst:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list
    
print(unique_elements("Nirdesh khanal"))

# 3. Create a function prime_numbers(limit) that returns a list of prime numbers up to the given limit.
def prime_numbers(limit):
    a = []
    for num in limit:
        if num // i == 0:
            a.append(num)
    return a
print(prime_numbers(100))

# 4. Write a function word_count(sentence) that returns a dictionary with words as keys and their frequency as values.

def word_count(sentence):
    words = sentence.split() 
    freq = {}
    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1
    return freq

print(word_count("this is a test this is simple"))
