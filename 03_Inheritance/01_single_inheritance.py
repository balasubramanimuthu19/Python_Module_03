
# Parent class
class Person:

    def display_name(self):
        print("Name: Balasubramani")


# Child class
class Student(Person):

    def display_department(self):
        print("Department: CSE")


# Creating object
stud1 = Student()

# Calling parent class method
stud1.display_name()

# Calling child class method
stud1.display_department()
