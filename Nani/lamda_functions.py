#simple lambda function
# A lambda function to add 10 to a number
# add_10 = lambda x: x + 10
# # print(add_10(5)) 


#lambda with two arguments
# A lambda function to multiply two numbers
# multiply = lambda a, b: a * b
# print(multiply(4, 5)) 


#using sorted function
# Sort a list of tuples by the second value
# data = [(1, 'apple'), (3, 'banana'), (2, 'orange')]
# sorted_data = sorted(data, key=lambda x: x[1])
# print(sorted_data)


#lambda using inside the function
# def make_multiplier(n):
#     return lambda x: x * n
# double = make_multiplier(2)
# triple = make_multiplier(3)
# print(double(5))  
# print(triple(5))  



#lambda to sort by custom rule
# Sort strings by their length
words = ["apple", "banana", "kiwi", "mango"]
sorted_words = sorted(words, key=lambda x: len(x))
print(sorted_words)  # Output: ['kiwi', 'mango', 'apple', 'banana']
