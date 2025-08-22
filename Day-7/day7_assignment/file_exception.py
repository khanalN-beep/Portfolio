
# # 1. Create a text file named data.txt and write the following lines into it using
# # Python:
# # Python is fun.
# # File handling makes it powerful.
# # Exception handling makes it reliable.

# with open("data.txt", "w") as f :
#     f.write("Python is fun.\n")
#     f.write("File handling makes it powerful. \n")
#     f.write("Exception handling makes it reliable.\n")
    
# # 2. Write a Python program to read the entire contents of data.txt and display it on the screen.
# with open("data.txt", "r") as f:
#     f_content = f.read()
#     print(f_content)

# # 3. Write a program to read only the first 10 characters from data.txt .
# with open("data.txt", "r") as x :
#     size_to_read = 10
#     file_content = x.read(size_to_read)
#     print(file_content)

# # 4. Use .readline() to read the first line only.
# with open("data.txt", "r") as x:
#     print(x.readline())

# # 5. Use a loop with .readline() or .readlines() to display all lines one by one.
# with open("data.txt", "r") as x:
#     file_contents = x.readlines()
#     # print(file_contents)
#     for line in file_contents:
#         print(line, end='')

# # 6. Write a program that takes user input and appends it to data.txt without overwriting existing content.
# with open("data.txt", "a") as a:
    
#     user_input = input("Enter the message:")
#     a.write(user_input)

# # 7. Write a program that creates another file named copy.txt and copies all content from data.txt into it.
# with open("data.txt", "r") as f:
#     with open("copy.txt", "w") as g:
#         f_content = f.read()
#         g.write(f_content)

# # 8. Write a program to count the number of words in data.txt .
# with open("data.txt", "r") as f:
#     content = f.read()
#     word = content.split()
#     # print(word)

#     word_count = len(word)
#     print(f"The number of words in data.txt is {word_count}")

#     # 9. Write a program to find and print the longest word in data.txt .
#     longest_word = max(word, key=len)
#     print(longest_word)

# # 10. Use the tell() and seek() methods to:
# # Print the current file pointer position.
# # Move the file pointer to the beginning and re-read the first line.
# with open("data.txt", "r") as f:
#     print("Pointer at start:", f.tell())
    
#     line = f.readline()
#     print("First line:", line.strip())
    
#     f.seek(0)
    
#     line_again = f.readline()
#     print("First line again:", line_again.strip())


# # Part B: Exception Handling
# # 1. Write a program that asks the user to enter a number and divides 100 by that
# # number.
# # Handle ZeroDivisionError and display an appropriate message.
# try:
#     num = float(input("Enter a number: "))
#     result = 100 / num
#     print(f"100 divided by {num} is {result}")
# except ZeroDivisionError:
#     print("Error: You cannot divide by zero!")
# except ValueError:
#     print("Error: Please enter a valid number.")

# # 2. Write a program that tries to open a file named missing.txt .
# # Handle FileNotFoundError gracefully.
# try:
#     with open("missing.txt", "r") as file:
#         content = file.read()
#         print(content)
# except FileNotFoundError:
#     print("Error: The file 'missing.txt' was not found.")

# # 3. Write a program to take a number from the user and convert it into an integer.
# # Handle ValueError if the user enters invalid input gracefully..

# try:
#     num = int(input("Enter a number: "))
#     print(f"The given integer is {num}")
# except ValueError:
#     print("Please, Kindly enter a valid number")

# # 4. Combine file handling with exception handling:
# # Ask the user to enter a filename.
# # Try to open and read the file.
# # If the file doesn’t exist, print a message like:
# # "File not found. Please check the filename."
# try:
#     user_input = input("Enter the name of the file you want to access:")
#     with open(user_input, "r") as f:
#         file = f.read()
#         print(f"File name : {file}")
# except FileNotFoundError:
#     print("File not found, Check the name of the file again.")
    

# # 5. Create a program that writes a list of numbers into a file. Then read back the
# # file and calculate the sum of numbers.
# # Add exception handling for ValueError (in case non-numeric data is inside
# # the file).
# try:
#     with open("num.txt","w") as f:
#         numbers = [1,2,3,4,10]
#         f.write(str(numbers))
#     with open("num.txt" , "r") as file:
#         num = file.read().split("[]")
#         # a = num
#         # print(a)
#         sum = 0
#         i = 0
#         print(num[i])
#         while i != len(num):
#             # sum += int(num[i])
#             num[i]
#             i += 1
#         # print(sum)
#         # print(len(a))
#         # for number in range(1, numbers):
#         #     print(number)
#         #     sum += number
#         #     # print(sum)
#         # print(sum)

# except ValueError:
#     print("Enter the correct value")

# 6. Write a program with a finally block that always closes the file after reading,
# even if an exception occurs.
