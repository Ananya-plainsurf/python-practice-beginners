# Class methods = Allow operations related to the class itself


# Instance methods = Best for operations on instances of the class (objects)
# Static methods = Best for utility functions that do not need access to class data
# Class methods = Best for class-level data or require access to class itself


class Student:
    count = 0
    total_gpa = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1
        Student.total_gpa += gpa

    # Instance method
    def get_info(self):
        return f"{self.name} gpa is: {self.gpa}"

    @classmethod
    def get_count(cls):
        return f"Total no of students: {cls.count}"

    @classmethod
    def get_average(cls):
        return f"Total average is: {(cls.total_gpa / cls.count):.2f}"


student1 = Student("ram", 23.43)
student1 = Student("dharam", 56.51)
student1 = Student("sham", 98.750)

print(Student.get_count())
print(Student.get_average())
