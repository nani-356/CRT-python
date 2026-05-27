#fibonacci series
# n=int(input("enter a terms"))
# def fibonacci(n):
#     if n==0:
#         return 0
#     elif n==1:
#      return 1
#     else:
#        return fibonacci(n-1)+fibonacci(n-2)
# print("fibonacci series", fibonacci(n))
# for i in range(n):
#    print(fibonacci(i), end=" ")


#fibonacci series
def f(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return f(n-1)+f(n-2)
n=int(input("enter the number"))
print(f(n))
    
