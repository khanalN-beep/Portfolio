import math
sqrt_value = math.sqrt(64)
fact_value = math.factorial(6)
pie_value  = math.pi

print("The square root of 6 is", sqrt_value)
print("The factorial of 6 id", fact_value)
print("The value of pie is", pie_value)

# 2. Use the random module to:

import random

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)
print("Random number:", random_number)

# Shuffle a list of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random.shuffle(numbers)
print("Shuffled list:", numbers)

# Pick a random element from a list
random_element = random.choice(numbers)
print("Random element:", random_element)

import random
import os
from datetime import datetime
import sys
import calendar

# 1. Generate 6 random lottery numbers
lottery_numbers = random.sample(range(1, 50), 6)   # 1 to 49
print("Lottery numbers:", lottery_numbers)


# 4. Print current system platform and Python version
print("System platform:", sys.platform)
print("Python version:", sys.version)

# 5. Print calendar of the current month
year = datetime.today().year
month = datetime.today().month
print("\nCalendar of this month:")
print(calendar.month(year, month))
