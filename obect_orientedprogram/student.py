class Student:
    def __init__(self,name):
        self.name = name
        self.Is_good = True
        self.passout = 2027
        self.marks = 86

    def show_marks(self):
        print(f" {self.name} got {self.marks} % marks.  ")

    def show_passout(self):
        print(f" {self.name} will be passout in year {self.passout}.")

class student1(Student):
        pass
class student2(Student):
        pass
class student3(Student):
        pass

student1 = Student("Siddhartha")
student2 = Student("Aman")
student3 = Student("Rohan")

print(student1.name)
print(student2.name)
print(student3.name)

student1.show_marks()
print(student3.Is_good)
student2.show_passout()
student3.show_passout()