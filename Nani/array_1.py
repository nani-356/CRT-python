# Array (list) creation
arr=[10, 20, 30, 40, 50]
#traversal
print("array elements:")
for i in arr:
    print(i,end=" ")


#insertion
arr.append(60)
print("\n after insertion:",arr)    
#deletion
arr.remove(30)
print("after deletion:",arr)

#selection an element
x=40
if x in arr:
    print(f"(x) found at index{arr.index(x)}")
else:
    print(f"(x)not found")    
    

