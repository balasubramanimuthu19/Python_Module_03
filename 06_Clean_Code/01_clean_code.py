# Clean Code Example

# Constant
COLLEGE_NAME = "Sri Shakthi Institute"

# Function to calculate total marks
def calculate_total(mark1, mark2, mark3):
    total = mark1 + mark2 + mark3
    return total

# Function to calculate average
def calculate_average(total):
    average = total / 3
    return average

# Student details
student_name = "Balasubramani"
department = "CSE"

# Marks
total_marks = calculate_total(85, 90, 95)
average_marks = calculate_average(total_marks)

# Display details
print("Student Name:", student_name)
print("Department:", department)
print("College:", COLLEGE_NAME)
print("Total Marks:", total_marks)
print("Average Marks:", average_marks)