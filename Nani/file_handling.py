#writing  to a file 
file=open("example.txt","w")
file.write("she is nice!")
file.close()

#reading  from a file
file=open("example.txt","r")
content=file.read()
print(content)
file.close()


file=open("example.txt","a")
file.write("she is nice!")
file.close()
