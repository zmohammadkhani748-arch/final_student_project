class Student:

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 20:
            self.grades.append(grade)
        else:
            print("Invalid grade! Grade must be between 0 and 20.")

    def calculate_average(self):
        if len(self.grades) == 0:
            return None
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        average = self.calculate_average()

        if average is None:
            return f"Name: {self.name}, ID: {self.student_id}, No grades available."

        return f"Name: {self.name}, ID: {self.student_id}, Average: {average:.2f}"

    def __eq__(self, other):
        avg1 = self.calculate_average()
        avg2 = other.calculate_average()

        if avg1 is None or avg2 is None:
            return False

        return avg1 == avg2


# Creating two students

student1 = Student("Zahra", 12345)
student2 = Student("Sara", 67890)

# Adding grades

student1.add_grade(18)
student1.add_grade(19)
student1.add_grade(17)

student2.add_grade(16)
student2.add_grade(18)
student2.add_grade(20)

# Displaying student information

print(student1)
print(student2)

# Comparing students

if student1 == student2:
    print("The students have equal averages.")
else:
    print("The students have different averages.")