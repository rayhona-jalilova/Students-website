class Student:
    def __init__(self, name, age, major):
        self.name = name
        self.age = age 
        self.major = major


student1 = Student("John Doe", 23, "Computer Science")

def introduce(student):
    print(f"{student1.name} is studying {student1.major} at age {student1.age}")