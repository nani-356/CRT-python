#bubble sort
list=[8,1,4,6,2,7,3]
n=len(list)
for i in range (n):
    for j in range(0,n-i-1):
      if list[j]>list[j+1]:
        list[j],list[j+1]=list[j+1],list[j]
      print("sorted list:", list)


#bubble sort in functions
list=[8,1,4,6,2,7,3]
def bubble_sort(list):
   n=len(list)
   for i in range (n):
    for j in range(0,n-i-1):
      if list[j]>list[j+1]:
        list[j],list[j+1]=list[j+1],list[j]
        return list
print("sorted list:", bubble_sort(list))

#selection sort
list=[7,5,4,2]
n=len(list)
for i in range(n):
  min_idx=i
  for j in range(i+1,n):
   if list[j]<list[min_idx]:
     min_idx=j
     list[j]=list[min_idx]
     print("sorted list:" , list)

#size of the list
l1=(2,3,4,6,5,"bharu",3,6,7)
print(l1.__sizeof__())

#single time repeited string 
str="acbedcabba"
for i in str:
    count=str.count(i)
    if count==1:
        print(i)

#anagrams
str1="listen"
str2="silent"
if sorted(str1)==sorted(str2):
    print(str2,"is an anagram of",str1)
else:
    print(str2,"is not an anagram of", str1)


    





