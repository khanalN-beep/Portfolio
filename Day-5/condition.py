
# 1. Write a program that checks if a number is positive, negative, or zero.
num = int(input("Enter a number:"))

if num > 0:
    print("The number is positive")
elif num < 0:
    print("The number is negative")
else:
    print("The number is zero")


# 2. Take a user’s age as input. If the age is:
# Less than 13 → print "Child"
# Between 13 and 19 → print "Teenager"
# 20 or above → print "Adult"

age = int(input("Enter the age:"))
if age < 13:
    print("Child")
elif 13<= age <=19:
    print("Teen Age")
else:
    print("Adult")


# 3. Write a program that checks whether a given number is even or odd.
num = int(input("Enter the number"))
if num % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")


# 4. Ask the user to enter a password. If the password matches "Python123" , print "Access Granted" , otherwise "Access Denied" .
user_password = str(input("Enter the password: "))
password = "Python123"

if user_password == password :
    print("Access Granted")

else:
    print("Access Denied")


# 1. Store a temperature value. If the temperature is above 30, print "It's hot" . Otherwise, print "It's normal" .
temperature = float(input("Enter the temperature: "))
is_hot = temperature > 30

if is_hot:
    print("Its hot")
else:
    print("It's normal")

# 2. Take two boolean variables: is_raining and has_umbrella .
# If it is raining and you have an umbrella → print "You can go outside" .
# If it is raining and not you don’t have an umbrella → print "Stay inside" .

is_raining = input("Is it raining(Yes/No)").lower()
has_umbrella = input("Do you have a umbrella(Yes/No)").lower()

if is_raining =="yes" and has_umbrella == "yes":
    print("You can go outside")
elif is_raining == "yes" or has_umbrella == "yes":
    print("Stay inside")



# 1. Write a program to simulate a grading system:
# 90+ → "A"
# 80–89 → "B"
# 70–79 → "C"
# 60–69 → "D"
marks = float(input("Enter the marks:"))
if marks > 90:
    print("A")
elif 80<marks<89:
    print("B")
elif 70<marks<79:
    print("C")
elif 60<marks<69:
    print("D")
else:
    print("F")


# 2. Create a simple traffic light system:
# If the light is "Red" → print "Stop" .
# If the light is "Yellow" → print "Get Ready" .
# If the light is "Green" → print "Go" .
# Otherwise → print "Invalid light color" .

light = str(input("Enter the color:")).title()
if light == "Red":
    print("Stop")
elif light == "Yellow":
    print("Get Ready")
elif light == "Green":
    print("Go")
else:
    print("Invalid light color")


# 3. Write a program that takes an integer from the user and:
# If it’s divisible by both 3 and 5 → print "FizzBuzz" .
# If it’s divisible by only 3 → print "Fizz" .
# If it’s divisible by only 5 → print "Buzz" .
# Otherwise → print the number itself.

num = int(input("Enter a number"))

if num % 3 == 0 and num % 5 == 0:
    print("FizzBuzz")
elif num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")
else:
    print(num)


# Part 4: Real-Life Scenarios
# 1. ATM Simulation:
# If balance ≥ withdrawal amount → print "Transaction successful" .
# Else → print "Insufficient balance" .

balance = int(input("Enter your balance:"))
withdrawl_amt = int(input("Enter the amount you want to withdraw:"))

if balance >= withdrawl_amt:
    print("Transaction successful")
else :
    print("Insufficient balance ")


# 1. Login System:
# Ask for a username and password.
# If both match your predefined values → print "Login successful" .
# If username is wrong → print "Invalid username" .
# If password is wrong → print "Invalid password" 

name="Nirdesh"
password = "Nirdesh@123"

username = str(input("Enter your username:"))
user_password = input("Enter your password:")

if name != username :
    print("Invalid username")
if password != user_password :
    print("Invalid password")


# 1. Write a program to check if a person is eligible to:
# Vote (age ≥ 18)
# Drive (age ≥ 16)
# Drink alcohol (age ≥ 21)

# vote_age = int(input("Enter your age(for voting):"))
# drive_age = int(input("Enter your age (for driving):"))
# drinking_age = int(input("Enter your age (for drinking):"))
age = int(input("Enter your age:"))

if age >=16:
    print("Drive drive drive")
    if age >=18:
        print("Vote vote vote")
    if age >= 21:
        print("Drink Drink Drink")
else:
    print("Not eligible")

# 1. Create a program for a rock-paper-scissors game between the user and the
# computer.
# User inputs rock , paper , or scissors .
# Computer randomly chooses one.
# Apply conditional statements to decide the winner.


import random
choice = ["rock", "paper", "scissor"]
user_choice = input("Enter either rock, paper or scissors:").lower()
computer_choice = random.choice(choice)
print("Computer Choice:",computer_choice)
if user_choice not in choice:
    print("Invalid choice:")
elif user_choice == computer_choice:
    print("It is a tie")
elif user_choice == "rock" and computer_choice == "scissors":
    print("You win")
elif user_choice == "scissors" and computer_choice == "paper":
    print("You win")
elif user_choice == "paper" and computer_choice == "rock":
    print("You win")
else:
    print("You lost")


# 1. Build a small quiz game:
# Ask 3 questions.
# If the user answers correctly, give them 1 point.
# After 3 questions, print their total score.

Question1 = input("Which country has the highest life expectancy?:")
if Question1.lower() =="monaco":
    print("Its correct")
else:
    print("Incorrect")

Question2 = input("Who was the Ancient Greek God of the Sun?:")
if Question2.lower == "helios":
    print("Correct!!")
else:
    print("Incorrect")

Question3 = input("What is the ancient mythological's snake that eats its own tail?:")
if Question3.lower() == "ouroboros":
    print("Correct!!!")
else:
    print("Incorrect")

