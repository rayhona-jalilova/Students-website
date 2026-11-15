class Students:
    pass


student1 = Students()
student2 = Students()
student3 = Students()
student4 = Students()

student1.name = "Мэри Шелли"
student1.age = 21
student1.id = 1
student1.gpa = 3.8

student2.name = "Марко Поло"
student2.age = 22
student2.id = 2
student2.gpa = 3.5

student3.name = "Альберт Эйнштейн"
student3.age = 23
student3.id = 3
student3.gpa = 3.9

students = [student1, student2, student3]



student4.name = "Никола Тесла"
student4.age = 24
student4.id = 4
student4.gpa = 3.7

students.append(student4)

for student in students:
    print(f"Имя: {student.name}, Возраст: {student.age}, ID: {student.id}, GPA: {student.gpa}")