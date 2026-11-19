class Students:
    def __init__(self, name, age, id, gpa):
        self.name = name
        self.age = age
        self.id = id
        self.gpa = gpa

student1 = Students("Мэри Шелли", 21, 1, 3.8)
student2 = Students("Марко Поло", 22, 2, 3.5)
student3 = Students("Альберт Эйнштейн", 23, 3, 3.9)
student4 = Students("Никола Тесла", 24, 4, 3.7)

print(f"His name is {student1.name}, his age is {student1.age} and his id is {student1.id}, his gpa is {student1.gpa}")