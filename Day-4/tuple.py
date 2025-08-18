# BASICS
# 1. Create a tuple containing five colors. Print the second and fourth color.
color = ("red", "yellow", "green", "blue", "purple")
print(color[1]) #second color
print(color[3]) #fourth color

# 2. Create a tuple with a single element. Verify its type is tuple .
element = (2,)
print(type(element))

# 3.Convert the list ["apple", "banana", "cherry"] into a tuple.
list1 = ["apple", "banana", "cherry"]
print(tuple(list1))

# 4. Concatenate two tuples (1, 2, 3) and (4, 5, 6) into one tuple.
t1 = (1,2,3)
t2 = (4,5,6)
print(t1 +t2)

# 5. Check whether "python" exists in the tuple ("java", "python", "c++") .
tuple1 = ('java', 'python', 'c++')
if 'python' in tuple1:
    print("Python is in the tuple") 
else:
    print("Python isn't in the tuple")

#Medium
#1. Given nums = (10, 20, 30, 40) , unpack them into four variables and print each.
nums = (10, 20, 30, 40)
a, b, c, d = nums
print(a)
print(b)
print(c)
print(d)

# 2. Find the index of the first occurrence of 5 in (1, 5, 7, 5, 9).
tuple1 = (1, 5, 7, 5, 9)
index1 = tuple1.index(5)
print(index1)

#3. Given t = ("a", "b", "c", "d", "e") , slice the tuple to get ("b", "c", "d") .
t = ("a", "b", "c", "d", "e") 
slice1 = t[1:4]
print(slice1)

# 4. Count how many times 2 appears in (2, 4, 2, 6, 2, 8) .
a = (2, 4, 2, 6, 2, 8)
index1 = a.count(2)
print(index1)

# 5. Merge two tuples and sort them into a new tuple.
x = (2,1,3,4,5)
y = (4,5,2,4,3)
a = x + y
print(a)
print(sorted(a))

#Challenging
# 1. Write a program to remove an element from a tuple (without directly modifying it).
tuple1 = (1, 2, 3, 4, 5)
tuple2 = tuple1[0:1] + tuple1[2:]
print(tuple2)

# 2. Given t = (("a", 1), ("b", 2), ("c", 3)) , convert it into a dictionary.
t = (("a", 1), ("b", 2), ("c", 3))
dict1 = dict(t)
print(dict1)

# 3. Swap two tuples: t1 = (1, 2) and t2 = (3, 4) → after swap t1 = (3, 4) , t2 = (1, 2).
t1 = (1,2)
t2 = (3,4)
t1, t2  = t2, t1
print(t1)
print(t2)

#4. Reverse a tuple without using slicing.
tuple1 = (1, 2, 3, 4, 5)
rev_tuple = tuple(reversed(tuple1))
print(rev_tuple)

#5. Create a tuple from user input where values are comma-separated.
user_input = input("Enter a value to separated by comma:" )
user_tuple = tuple(user_input.split(","))
print ("The tuple is: ", user_tuple)

