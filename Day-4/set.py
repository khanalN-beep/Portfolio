# Basic (Concept & Syntax)
#1. Create a set with the values {1, 2, 3, 4, 5} and print it.
set1 = {1,2,3,4,5}
print(set1)

#2. Create an empty set and verify its type.
set2 = {}
print(type(set2))

#3. Add an element "python" to a set.
a = {"java","c++"}
a.add("python")
print(a)

#4. Remove an element from a set using both .remove() and .discard() and observe the difference.
set1= {1,2,3,4,5}
set1.remove(1)
print(set1)
set1.discard(2)
print(set1)

#5. Check if 10 exists in {5, 10, 15, 20} .
x = {5, 10, 15, 20}
print(10 in x)

# Medium
# 1. Find the union of {1, 2, 3} and {3, 4, 5} .
a = {1, 2, 3}
b = {3, 4, 5}
c = a | b
print(c)

# 2. Find the intersection of {10, 20, 30} and {20, 40, 60} .
a = {10, 20, 30}
b = {20, 40, 60}
c = a & b
print(c)


# 3. Find the difference between {1, 2, 3, 4} and {3, 4, 5, 6} .
a  ={1,2,3,4}
b = {3,4,5,6}
c = a -b
print(c)


# 4. Create a set from a string and print it.
a = {"Nirdesh", "Nishant", "Anish"}
print(a)

# 5. Remove duplicates from a list using a set.
a = [1,2,2,3,3,4,5,6,6,7]
b=set(a)
print(b)

# Challenging
# 1. Given two sets, check if one is a subset of the other.
a = {1,2,3,4,5}
b = {4,5,6,7,8}
print(a.issubset(b))        

# 2. Write a program to find elements that are in either of two sets but not in both.
a = {1,2,3,4,5}
b = {4,5,6,7,8}
print(a^b)

# user_input1 = input("Enter a number: ").split()
# user_input2 = input("Enter another number: ").split()
# result = int(user_input1) ^ int(user_input2)

# print("Element in either set or not in both is: ", result)
# 4. Given a sentence, find all unique words using a set.
sentence = "This is a test. This test is simple."
words = sentence.lower().split()
unique_words = set(words)
print(unique_words)


# 3. Use set comprehension to create a set of squares from 1 to 10.
squares = {x**2 for x in range(1, 11)}
print(squares)







