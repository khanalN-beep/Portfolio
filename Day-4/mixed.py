# 1. Create a tuple of numbers, convert it to a set, and then back to a tuple.
numbers = (1, 2, 3, 4, 5, 2, 3)
unique_tuple = tuple(set(numbers)) # tuple to set to tuple

print("Original tuple:", numbers)
print("After conversion:", unique_tuple)


# 2. Given a list with duplicates, convert it to a tuple with only unique values.
my_list = [1, 2, 2, 3, 4, 4, 5]
unique_tuple = tuple(set(my_list))
print("Unique tuple:", unique_tuple)


# 3. Given t = (1, 2, 3, 2, 4, 1) , find all unique elements and store them in a set.
t = (1, 2, 3, 2, 4, 1)
unique_elements = set(t)

print("Unique elements:", unique_elements)


# 4. Store 5 tuples (name, age) in a set and display all people older than 25.
people = {("Nirdesh", 19), ("Babita",21 ), ("Prava", 20), ("Krishna", 21), ("Rukesh", 21)}
# name, age = people 

print("People older than 25:")
for name, age in people:
    if age > 25:
        print(name, age)



# 5. Find common elements between two tuples using sets.
t1 = (1, 2, 3, 4, 5)
t2 = (4, 5, 6, 7, 8)

# convert to sets and find intersection
common = set(t1) & set(t2)

print("Common elements:", common)
