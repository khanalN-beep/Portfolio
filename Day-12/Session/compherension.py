# # without comprehension
# numbers= [1,2,3,4,5,6]
# sq = []

# for i in numbers:
#     if i % 2 == 0: 
#         sq.append(i ** 2)


# print(sq)  
# # [expression for in numbers if condition]

# # # by comprehension
# numbers = [1,2,3,4,5,6]
# print([i*i for i in numbers]) # print square of all numbers
# print([i*i for i in numbers if i % 2 == 0]) # print sq of even


# numbers= [1,1,2,4]
# result = []
# for i in numbers:
#     if i % 2 == 0: 
#         result.append("even")
#     else:
#         result.append("odd")


# print(result)  
# print(['Even' if i % 2 == 0 else "odd" for in numbers ])

# numbers = [1,2,3,4,5,6]
# # print(set(numbers))
# print({ i*i for i in numbers}) 
# print({i*i for i in numbers if i % 2 == 0})
# print({'odd' if i % 2 == 0 else 'even' for i in numbers})

# result = {}
# for i in range(5):
#     if i % 2 == 0:
#         result[i] = i ** 2

# print(result)


print({i**2:i for i in range(5) if i %2 ==0 })


{}



