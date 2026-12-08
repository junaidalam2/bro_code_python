# Class methods = allow operations related to the class itself (and not an instance of the class)



class Student:

    count = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1


    # INSTANCE METHOD
    def get_info(self):
        return f"{self.name} {self.gpa}"


    @classmethod
    def get_count(cls):
        return f"Total number of students : {cls.count}"



print(Student.get_count())