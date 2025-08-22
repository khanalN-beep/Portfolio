# # 1. Print numbers from 1 to 10 using a for loop.
# for x in range(1,11):
#     print(x)

# # 2. Print all even numbers between 1 and 50.
# for c in range(2,50,2):
#     print(c)

# # 3. Print the multiplication table of a number (e.g., 5 x 1 = 5 , ...).
# number = 5
# for y in range(1,11):
#     print(f"{number}*{y} = {number * y}")

# # 4. Write a program to calculate the sum of first 100 natural numbers.
# x = 0
# for i in range(1,101):
#     x += i 
# print(x)

# # 5. Print each character of a string "Python" using a for loop.
# string1 = "Python"
# for character in string1:
#     print(character)


# #Part 2: Basics of while Loops
# # 1. Print numbers from 1 to 10 using a while loop.
# x = 1
# while x <= 10:
#     print(x)
#     x+=1

# # 2. Keep asking the user for a number until they enter 0 (then stop)
# num = int(input("Enter a number 0 to stop: "))
# while num != 0:
#     num = int(input("Enter a number 0 to stop: "))
#     print("You entered:", num)

# # 3. Write a program that prints numbers 10 down to 1 using a while loop.
# x = 10
# while x >= 1:
#     print(x)
#     x -= 1

# # 4. Create a program that keeps asking for a password until the correct one ( "Python123" ) is entered.
# password = "Python123"
# ab=True
# while ab:
#     user_password = input("Enter your password: ")
#     if user_password == password:

#         print("You can enter")
#         ab=False
#     else:
#         print("Incorrect password, try again")

# #5. Write a program that keeps rolling a dice (random 1–6) until it rolls a 6 .
# import random
# ab = True
# while ab:
#     roll = random.randint(1,6)
#     print(roll)
#     if roll == 6:
#         print("YOU ROLLED SIXX!!!!!!!!!!!!!!!")
#         ab = False
# # 1. Print numbers from 1 to 20, but skip multiples of 5.
# x = 0
# while x < 20:
#     # print(x)
#     x +=1
#     if x % 5 == 0:
#         continue
#     print(x)


# # 2. Ask the user to enter numbers. Stop when they enter a negative number, then print the sum of all entered positive numbers.
# # a = int(input("Enter your  numbers:"))
# ab = True
# b = []
# while ab:
#     a = int(input("Enter your  numbers:"))

#     if a > 0:
#         b.append(a)
#     elif a < 0:
#         e=sum(b)
#         print(e)
#         break

# # 3. Write a program that checks if a number is prime (use a loop).
# ab = True
# while ab:
#     num = int(input("Enter a number: "))

#     if num > 1:
#         for i in range(2, num):
#             if (num % i) == 0:
#                 print(num,"is not a prime number")
#                 ab = False
#                 break

# a,b = 0,1

# for i in range (1,10):
#     a,b=b,a+b
#     # c=a
#     # a=b
#     # b=c+b
# print(a,b) 


# # # 5. Write a program that finds the factorial of a number using a loop.
# num = int(input("Enter a number: "))
# fact = 1

# for i in range(1, num + 1):
#     fact = fact * i

# print("Factorial:", fact)




# for i in range(5):
#     print("*" * 5) 


# # Right-angled triangle of stars\
# rows = 5

# for i in range(1, rows + 1):
#     print("*" * i)

# # 3. Create a number pyramid like this (for n=5 ):
# # 1
# # 12
# # 123
# # 1234
# # 12345
# num = int(input("Enter a number: "))
# fact = 1

# for i in range(1, num + 1):
#     fact = fact * i

# print("Factorial:", fact)



# # # 1. Simulate a bank account system:
# # Start with balance = 1000 .
# # Keep asking deposit/withdraw until user types "exit" .
# # Update balance after each operation.
# # balance = 1000

balance = 1000
ab = True
while True:
    process = input("What would you like to do(deposit/withdraw/exit):").lower()
    if process == "deposit":
        deposit_amt = int(input("Enter your amount:"))
    if process == "withdraw":
        withdraw_amt = int(input("Enter the amount you want to withdraw:"))
    if process == "exit":
        total_amount =  balance + deposit_amt - withdraw_amt
    print("Total balance is", total_amount) 

# 2. Write a program that prints all pairs (i, j) where i and j are numbers from 1 to 3
for num in (1,2,3):
    for num1 in (1,2,3):
        print((num, num1))


