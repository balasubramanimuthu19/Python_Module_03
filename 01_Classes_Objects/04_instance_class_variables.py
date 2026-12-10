
class Student:

    # Class variable
    college = "Sri Shakthi Institute"

    def __init__(self, name, dept):
        # Instance variables
        self.name = name
        self.dept = dept

    def display(self):
        print("Name:", self.name)
        print("Department:", self.dept)
        print("College:", Student.college)


# Creating objects
stud1 = Student("Balasubramani", "CSE")
stud2 = Student("Justin", "EEE")

# Display details
stud1.display()

print("------------------")

stud2.display()
