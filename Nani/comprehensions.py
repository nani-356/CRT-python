# #list comprehensions
# #squares of nums

# squares=[x**2 for x in range(1,6)]
# print(squares)

# #even numbers
# evens=[x for x in range(10) if x%2==0]
# print(evens)

# #extract vowels from string
# string="manager"
# vowels=[ch for ch in string if ch in "aeiou"]
# print(vowels)


# #flatten a matrix
# matrix=[[1,2],[3,4],[5,6]]
# flat=[num for row in matrix for num in row]
# print(flat)

# #length of the words
# words=["apple","banana","orange"]
# lengths=[len(word) for word in words]
# print(lengths)



#set comprehensions
#unique squares
squares={x**2 for x in [1,2,2,3,4]}
print(squares)

#unique vowels
text="comprehension"
vowels={ch for ch in text if ch in "aeiou"}
print(vowels)

#multiples of 3
multiples={x for x in range(1,20) if x%3==0}
print(multiples)

#remove duplications
nums=[1,2,3,2,4,5,4]
unique={n for n in nums}
print(unique)


#first letter of words
words=["bat","hat","mat"]
letters={w[0] for w in words }
print(letters)