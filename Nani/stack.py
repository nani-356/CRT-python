#stack implementation using list

# stack=[]

# #push
# stack.append(10)
# stack.append(20)
# stack.append(30)
# print("stack:",stack)

# #pop
# print("popped:",stack.pop())
# print("stack after pop:",stack)

# #peek
# print("top element:",stack[-1])



#stack implementation using dequeue
from collections import deque

stack=deque()
#append()funnction to push
#element in the stack
stack.append('a')
stack.append('b')
stack.append('c')

print('intial stack:')
print(stack)

#pop
print('\n elements popped from stack:')
print(stack.pop())
print(stack.pop())
print(stack.pop())
print('\n stack after elements are popped:')
print(stack)

#uncommenting print(stack.pop())
#will cause an error





