# Student Grades Management

students = {
    "Rahul": "A",
    "Priya": "B",
    "Amit": "C"
}

print("Existing Student Grades:")
print(students)

name = input("Enter student name: ")
grade = input("Enter student grade: ")

if name in students:
    students[name] = grade
    print("Student grade updated successfully!")
else:
    students[name] = grade
    print("New student added successfully!")

print("\nAll Student Grades:")

for student, grade in students.items():
    print(student, ":", grade)
