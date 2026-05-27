#class and object

# class Student:
#     species = "human" #class attribute

#     def __init__(self,name,age):
#         self.name=name #instance attribute
#         self.age=age
# student1 = Student("ram",5)
# student2 = Student("riya",7)

# print(student1.name,student1.age,student1.species) #access class and instance attribute
# print(student2.name,student2.age,student2.species)
# print(Student.species)




# Single inheritance
class Student:
    def display_name(self):
        print(f"Student's Name: (johny)")
class Student1(Student):
    def sound(self):
        print(f"student name")

# multilevel inheritance
class student2(Student1):
    def guide(self):
        print(f"students")

student1= student2()
student1.display_name()
student1.sound()
student1.guide()

# multilevel inheritance example2
# class A:
#     def display_A(self):
#         print("fruits")
# class B(A):
#     def display_B(self):
#         print("apple")

# class C(B):
#     def display_C(self):
#         print("orange")
# s=C()
# s.display_A()
# s.display_B()
# s.display_C()