# class Student:
#     def __init__(self, name):
#         self.name = name
#     def __del__(self):
#         print(self.name)
# s1 = Student("Atharv")


#Mini project

# class Student:
#     def __init__(self, name, roll_no, course):
#         self.name = name
#         self.roll_no = roll_no
#         self.course = course
#
#     def display(self):
#         print("Name:", self.name)
#         print("Roll Number:", self.roll_no)
#         print("Course:", self.course)
#
#
# class CollegeStudent(Student):
#     def __init__(self, name, roll_no, course, semester):
#         super().__init__(name, roll_no, course)
#         self.semester = semester
#
#     def display(self):
#         super().display()
#         print("Semester:", self.semester)
#
#
# # Object
# s1 = CollegeStudent("Atharv", 35, "Computer Engineering", 4)
#
# # Display Details
# s1.display()







