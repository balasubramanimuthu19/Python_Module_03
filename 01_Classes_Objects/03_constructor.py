
class Student:

    # Constructor
    def __init__(self, name, dept):
        self.name = name
        self.dept = dept

    # Method
    def display(self):
        print("Student Name:", self.name)
        print("Department:", self.dept)


# Creating objects
stud1 = Student("Balasubramani M", "CSE")
stud2 = Student("Justin", "EEE")

# Display details
stud1.display()

print("----------------")

stud2.display()
