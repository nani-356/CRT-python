# try:
#     num=int(input("enter the number:"))
#     print("you entered",num)
# except ValueError:
#     print("oops!that is not a valid number")    
# finally:
#     print("program ended")    




# try:
#     x=10/0
# except ZeroDivisionError:
#     print("Error:cannot divide by zero")    


# try:
#     num=int("abc")    
# except ValueError:    
#     print("Erroe:Invalid value for conversion")


# try:
#     result="5"+5
# except TypeError:
#     print("Error:wrong data type used")        



#square
square=lambda x:x**2
print("square of 6 is:",square(6))

#sum of 2 num
add=lambda a,b:a+b
print("sum of two numbersis:",add(3,6))


#max ot 2 num
maximum=lambda x,y: x if x>y else y
print("max of two numbers:",maximum(20,40))



