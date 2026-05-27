# # # write a python program  to swap two tuples
# # # tuple1=(1,2,3,4,5)
# # # tuple2=(6,7,8,9,10)
# # # temp=tuple1
# # # tuple1=tuple2
# # # tuple2=temp
# # # print("tuple1=",tuple1)
# # # print("tuple2=",tuple2)

# # # create a nested tuple and access the third element of the second tuple
# # # nested_tuple = ((1,2,3),(4,5,6),(7,8,9))
# # # element = nested_tuple[1][2]
# # # print("nested tuple:", nested_tuple)
# # # print("third element of the second tuple:",element)

# # # find the sum and average of numbers
# # # t1=(1,2,3,5,7,9)
# # # total = sum(t1)
# # # average = total / len(t1)
# # # print("t1 in tuple:",t1)
# # # print("sum of t1:",total)
# # # print("average of t1:",average)

# # # sets
# # # to find the union ,intersection
# # # s1={10,20,30}
# # # s2={10,50,20}
# # # print(s1.union(s2))
# # # print(s1.intersection(s2))
# # # print(s1.difference(s2))
# # # print(s1.symmetric_difference(s2))


# # # remove common elements and print the updated sets
# # # s1={1,2,3,4}
# # # s2={3,4,5,6}
# # # set1=s1-s2
# # # set2=s2-s1
# # # print("set1:",set1)
# # # print("set2:",set2)

# # #to check if a set is subset or another set
# # def is_subset(set_a,set_b):
# #     if set_a.issubset(set_b):
# #        print("set a is a subset of set b")
# #     else:
# #         print("set a is not a subset of set b")
# # set_a={1,2}
# # set_b={1,2,3,4,5} 
# # is_subset(set_a,set_b)          


# # create a set from a string and remove all vowels
# text = "programming"
# s = set(text)
# print("original set:", s)
# vowels = {'a','e','i','o','u'}
# s = s.difference(vowels)
# print("sets after removing vowels:", s)

# s1={'a','e','i','o','u'}
# s2={'b','h','a','v','y','a'}
# print(s1^s2)

# word 
# sentence = input("enter a sentence")
# words = sentence.lower().split()
# print(words)
# freq = ()

# for w in words:
    
#     freq[w] = freq.get(w, 0) + 1
# print(freq)

# num=int(input("enter a number:"))
# def sum_numbers(n):
#     if n==0:
#         return 0
#     else: 
#         return n + sum_numbers(n-1)
#     print("sum of numbers from 1 to",num,"is",sum_numbers(num))

def factorial(n):
    if n==1:
        return 1
    else:
        return n*factorial(n-1)
n=5
print("factorial:" , factorial(n)) 