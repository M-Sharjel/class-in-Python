class Student:


    def __init__(self,name,roll_no,course):
        self.name = name
        self.roll_no = roll_no
        self.course = course

    def fun(self):
       return f"Name:{self.name.title()},Roll Number{self.roll_no},Course:{self.course.title()}"

s1 = Student("Ali", 112, "CS")
s2= Student("Ali", 112, "CS")
s3=Student("Ali", 112, "CS")
Students=[s1,s2,s3]
for teacher in Students:
    print(teacher.fun())