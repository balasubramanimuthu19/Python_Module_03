
class Student:

    college = "Sri Shakthi Institute"

    # Instance method
    def display(self):
        print("Name:", self.name)
        print("Department:", self.dept)

    # Class method
    @classmethod
    def college_name(cls):
        print("College:", cls.college)

    # Static method
    @staticmethod
    def welcome():
        print("Welcome to Python OOP!")


# Creating object
stud1 = Student()
stud1.name = "Balasubramani"
stud1.dept = "CSE"

# Calling methods
stud1.display()

Student.college_name()

Student.welcome()
