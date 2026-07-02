#from classvar import student
class student:
    passout = 2028
    no_student = 0
    def __init__(self,name,age):
        self.name = name
        self.age = age
        student.no_student += 1

student1 = student("Sohan",24)
student2 = student("Mukesh",26)

print(f"The numebr of student of batch {student.passout} was {student.no_student}")
print(student1.name)
print(student2.name)
print(student1.age)
