class Students:
    no_of_students = 0
    year = 2025

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Students.no_of_students += 1


student1 = Students("Ananya", 27)
student2 = Students("Kim", 30)
student3 = Students("Bhaskar", 29)

print(f"Hi i am {student1.name} and my age is {student1.age}")
print(f"Hi i am {student2.name} and my age is {student2.age}")
print(f"Hi i am {student3.name} and my age is {student3.age}")

print(f"No of students graduating in year {Students.year} is {Students.no_of_students}")
