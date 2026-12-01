
class Student:
    def __init__(self, id, name, age, gpa):
        self.id = id
        self.name = name
        self.age = age
        self.gpa = gpa

    def display_info(self):
        print("ID:", self.id)
        print("Имя:", self.name)
        print("Возраст:", self.age)
        print("GPA:", self.gpa)

    def update_gpa(self, new_gpa):
        if 0 <= new_gpa <= 5:
            self.gpa = new_gpa
            print("GPA успешно обновлён!")
        else:
            print("Ошибка! GPA должен быть от 0 до 5.")

    def is_excellent(self):
        return self.gpa >= 4.5


student1 = Student(1, "Али", 19, 4.8)
student2 = Student(2, "Mira", 18, 4.2)
student3 = Student(3, "Barkamol", 20, 3.9)



student1.display_info()
print("Отличник:", student1.is_excellent())

print("------------------")

student2.display_info()
student2.update_gpa(4.7)
print("Отличник:", student2.is_excellent())

print("------------------")

student3.display_info()
student3.update_gpa(5.5)
print("Отличник:", student3.is_excellent())
