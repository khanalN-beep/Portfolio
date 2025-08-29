# List Comprehension Tasks
# 1. Squares of numbers
# Generate a list of squares for numbers from 1 to 20.
print([i**2 for i in range(1,20)] )

# 2. Even numbers
# Extract all even numbers from a given list:
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print([i for i in numbers if i % 2 == 0] )


# 3. First letter of each word
# Given: words = ["apple", "banana", "cherry", "date"]
# Create a list of their first letters.
words = ["apple", "banana", "cherry", "date"]
print([i[0] for i in words])

# 4. Numbers divisible by both 3 and 5
# From 1 to 100, create a list of numbers divisible by both 3 and 5.
print([i for i in range(1,100) if i % 3  == 0 if i % 5 == 0  ])


# 5. Flatten a nested list
# Convert: nested = [[1, 2], [3, 4], [5, 6]] → [1, 2, 3, 4, 5, 6]
nested = [[1, 2], [3, 4], [5, 6]]
print([i for i in nested for i in i]) # for loop to get the i and for loop to get i in i

# i for i in nested : [[1,2],[3,4],[5,6]]
    #[1,2,3,4,5,6]



# Set Comprehension Tasks
# 1. Unique vowels
# Extract unique vowels from: "Programming in Python"
vowel = "AEIOUaeiou"
sentence = "Programming in Python"
print({i for i in sentence if i in vowel })


# unique_vowel = {}
# for i in sentence:
#     if i in vowel:
#         unique_vowel.append(i)
# print(unique_vowel)


# 2. Remove duplicates
# Convert the following list to a set using comprehension:
nums = [1, 2, 2, 3, 4, 4, 5, 6, 6]
print({i for i in nums})

# 3. Square of unique numbers
# From the above list, create a set of their squares.
nums = [1, 2, 2, 3, 4, 4, 5, 6, 6]
print({i**2 for i in nums})


# 4. Common letters between two words
# Find common letters between "python" and "typhoon" using set comprehension.
a = "python"
b = "typhoon"
print({i for i in a if i in b})


# 5. Non-repeating characters
# From: "hello world" , extract characters that appear only once.
a = "hello world"
# print(a.count)
print({i for i in a if a.count(i)==1})


# Dictionary Comprehension Tasks
# 1. Number and its square
# Create a dictionary for numbers from 1 to 10 where keys are numbers and
# values are their squares.
print({i:i**2 for i in range(1,10)})

# 2. Character frequency
# Count frequency of each character in "banana" .
a = "banana"
print({i:a.count(i) for i in a })


# 3. Swap keys and values
# Convert:
data = {'a': 1, 'b': 2, 'c': 3} # → {1: 'a', 2: 'b', 3: 'c'}
print({k:i for i,k in data.items() })


# 4. Filter by value
# Given:
# scores = {'Alice': 85, 'Bob': 60, 'Charlie': 90, 'David': 55}
# Create a dictionary of students who scored above 70.

scores = {'Alice': 85, 'Bob': 60, 'Charlie': 90, 'David': 55}
print({i:k for i,k in scores.items() if k > 60})

# 5. Convert two lists to dictionary
# Keys: ['name', 'age', 'city']
# Values: ['John', 25, 'New York']
# Combine them into a dictionary.
keys = ['name', 'age', 'city']
Values = ['John', 25, 'New York']
print({i:k for i,k in zip(keys, Values)})