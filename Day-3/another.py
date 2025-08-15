# Use sum() to add a list of integers
numbers1 = [10, 20, 30, 40, 50]
total1 = sum(numbers1)
print("Sum of the list:", total1)

# Use max() and min() to find the largest and smallest of three numbers.
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the first number: "))
num3 = int(input("Enter the first number: "))
largest = max(num1, num2, num3)
smallest = min(num1, num2, num3)

print("This is the largest number:", largest)
print("This is the smallest number:", smallest)

# check if the number is even or odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"The number {num} is Even.")
else:
    print(f"The number {num} is Odd.")


# Convert seconds into hours, minutes, and seconds format.
total_seconds = int(input("Enter total seconds: "))

hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60

print(f"{hours} hours, {minutes} minutes, {seconds} seconds")

#Calculate compound interest for a given principal, rate, and time.
principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the rate of interest: "))
time = int(input("Enter the time in years: "))
# Calculate compound interest
Ci = principal * (1 + rate / 100) ** time
print("The compound interest is: ", Ci)


import math #build-in librararies  

x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print("The distance between two points is:", distance)
