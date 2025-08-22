# Basic (Concept & Syntax)
# 1. Create a dictionary with keys "name" , "age" , and "city" and print it.
dict1 = {"name" : "Nirdesh", "age" : 19, "city": "Kathmandu"}
print(dict1)

# 2. Access the value of "age" from {"name": "John", "age": 25, "city": "London"} .
dict2 = {"name": "John", "age": 25, "city": "London"} 
print(dict2["age"])

#3. Add a new key-value pair "country": "UK" to an existing dictionary.
dict2["country"] = "UK"
print(dict2)
dict2["city"] = "paris" # 4. Change the value of "city" to "Paris" in a given dictionary.
print(dict2)
del dict2["age"] #5. Delete the "age" key from a dictionary.
print(dict2)

# 1. Check if the key "salary" exists in {"name": "Sam", "salary": 5000} .
dict3 = {"name": "Sam", "salary": 5000}

if "salary" in dict3:
    print("Key 'salary' exists")
else:
    print("Key 'salary' does not exist")

# 2. Merge two dictionaries {1: "a", 2: "b"} and {3: "c", 4: "d"} into one.
dict1 = {1: "a", 2: "b"}
dict2 = {3: "c", 4: "d"}
merged_dict = dict1 | dict2
print(merged_dict)

# 3. Get all keys and all values separately from a dictionary.
keys = list(merged_dict.keys()) # Get all keys
print(keys)
values = list(merged_dict.values()) # Get all values
print(values)


# 4. Create a dictionary from two lists: keys = ["a", "b", "c"] and values = [1, 2, 3] .
keys = ['a','b','c']
values = [ 1, 2, 3]

new_dict = dict(zip(keys, values)) # Create a dictionary from two lists
print(new_dict)


# 5. Count how many times each letter appears in "banana" using a dictionary.
word = "banana"
d={}
d["a"]=word.count("a")
d["b"]=word.count("b")
d["b"]=word.count("b")
d["n"]=word.count("n")
print(d)

# Challenging
# 1. Write a program to get the key with the maximum value in a dictionary.
my_dict = {"a":1,"b":2,"c":3,"d":4,"e":5,"f":6}
max_value = max(my_dict.values())


print(max_value)

# 2. Invert a dictionary so that its values become keys and keys become values.

my_dict = {"a": 1, "b": 2, "c": 3}
inverted_dict = {}

for key, value in my_dict.items():
    inverted_dict[value] = key

print(inverted_dict)



#3. Given a nested dictionary of student details, print the names of students who scored more than 80 in math.
students = {
    "student1": {"name": "Nrdesh", "math": 85, "english": 80},
    "student2": {"name": "Ronak", "math": 78, "english": 82},
    "student3": {"name": "Anisha", "math": 85, "english": 88},
}

for student in students.values():
    if student["math"] > 80:
        print(student["name"])

# 4. Write a program to sort a dictionary by its values in ascending order.

my_dict = {"a":1, "b":11, "c":3 }
items = list(my_dict.items())  #(('a',b),('b',11),('c', 3))
# item = tuple(my_dict)
# print(item)
maxx=0
kett=0
print(items)
for i in range(len(items)):
    if items[i][1]>maxx:
        maxx=items[i][1]
        kett=items[i][0]
print(maxx)
print(kett)


# my_dict = {
#     "name": "Nirdesh",
#     "age": None,
#     "city": "Samakhusi",  
#     "email": None,
#     "country": "Nepal"
# }

# # Remove keys with None values
# cleaned_dict = {k: v for k, v in my_dict.items() if v is not None}

# print("Original dictionary:", my_dict)
# print("After removing None values:", cleaned_dict)

