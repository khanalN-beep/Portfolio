    #Store your favorite code in a variable
a = "Life is good"
print(a)

    #print its length
print(len(a))
    #print its first and last character
print(a[0])
print(a[-1])

    #store your first and last name in different variables and combine them with space in between
x = "Nirdesh"
y = "Khanal"
print(x+ " "+ y)

    #print python 10 times (repetation)
p = "python"
print(p *10)

    #convert python into all uppercase and lowercase
q = "Learning python"
print(q.upper())
print(q.lower())
print(q.title())

    #Remove Space from "Clean me"
a = "Clean me"
print(a.replace(" ", ""))

b = " Clean me "
print(a.strip())

    #Replace dog with cat in "I have a dog"
x = "I have a dog"
print(x.replace("dog", "cat"))  

    #count how many times a appears in banana
x = "banana"
print(x.count("a"))

    #Extract "thon" from "python"
p = "python"
print(p[2:6])

    #From "I love programming" , extract "love"
a = "I love programming"
print(a[2:6])

    #Reverse the string "python"
x = "Python"
print(x[::-1])


    #using escape character print
print("nginx\nCopyEdit\nHello\nworld")
print("makefile\nCopyEdit\nName: John\nAge: 25")


    #Check if "Python" is present in "I love Python programming" .
a = "I love Python"
b = a.split()  # ["I", "love", "Python"]

if "Python" in b:
    print('"Python" is present in the sentence.')
else:
    print('"Python" is not present in the sentence.')


  # Find the index of "code" in "Let's code in Python" .
sentence = "Let's code in Python"
words = sentence.split()  # ["Let's", "code", "in", "Python"]

print(words.index("code"))

    #Use .format() to print: "Temperature today is 30°C"
temperature = 30
print("Temperature today is {}°C".format(temperature))


    #Use f-string to print: "My name is Alice and I am 20 years old."
name = "Alice"
age = 20
print(f"My name is {name} and I am {age} years old.")



    #Ask the user for a sentence and count the number of words.
a = input("Enter a sentence: ")
b = len(a.split())
print("Number of words:", b)


    # Replace all vowels in a string with "*" .
text = "Hello World"
vowels = "aeiouAEIOU"
k = "*"

for v in vowels:
    text = text.replace(v, k)

print(text)



    #take a string from a user and check if it is palindrome or not
user_input = input("Enter a string: ")

reversed_string = user_input[::-1]  
print("Reversed string:", reversed_string)

if user_input == reversed_string:
     print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")


  #Input: "World Health Organization" → Output: "WHO" 
text = "World Health Organization"
words = text.split()  # ['World', 'Health', 'Organization']

a = ""
for word in words:
    # Take the first character of each word and convert it to uppercase
    a += word[0].upper()

print("Ans:", a) 
   

# Ask user for a sentence and replace one word with another.

a = input("Enter a sentence: ")
b = input("Enter the word to replace: ")
c = input("Enter the new word: ")

new_a = a.replace(b,c)

print (new_a)

# Username Generator
# Input: First name, last name, and birth year.
# Output: firstname.lastnameYY (e.g., john.smith98 ).

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
birth_year = input("Enter your birth year (YYYY): ")

username = f"{first_name}{last_name}{birth_year}"
print("Your username is:", username)

# Generate a password
word = input("Enter a word: ")
rev_words = words[::-1].upper()

random_number = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
password = rev_words + random_number

print("Generated password:", password)


# For each word, move the first letter to the end and add "ay" .
sentence = input("Enter a sentence: ")
words = sentence.split()

for word in words:
    pig_latin_words = [word[1:] + word[0] + "ay"]

print(pig_latin_words)