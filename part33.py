

class Student:

    class_year = 2024
    num_students = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.num_students += 1



student1 = Student('Junaid Alam', 21)
student2 = Student('Spongbob Squarepants', 25)

print(student1.name)
print(Student.class_year)
print(Student.num_students)
