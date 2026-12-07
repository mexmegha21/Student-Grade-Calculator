class Student:
    def __init__(self,name,marks):
        self.name=name
        if marks<0 or marks>100:
            raise ValueError('Marks must be between 0 to 100')
        self.marks=marks
    def calculate_grade(self):
        if self.marks>=90:
            return 'A'
        elif self.marks>=75:
            return 'B'
        elif self.marks>=50:
            return 'C'
        elif self.marks<50:
            return 'Needs Improvement'
    def display_student_info(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("-----------------------------")

students = [
    Student("Arun", 95),
    Student("Priya", 82),
    Student("Rahul", 65),
    Student("Meena", 40)
]

for student in students:
    student.display_student_info()