class Student:
    def __init__(self, name, age, gpa):
        self.name = name
        self.age = age
        self._gpa = 0
        self.set_gpa(gpa)

    @property
    def gpa(self):
        return self._gpa

    def set_gpa(self, value):
        if value < 0 or value > 5:
            raise ValueError("GPA must be between 0 and 5")
        self._gpa = value

    def is_excellent(self):
        return self._gpa >= 4.5


student = Student("Alice", 20, 4.5)

print(student.gpa)

student.set_gpa(4.8)

print(student.is_excellent())
