# Write to a File

file = open("student_data.txt", "w")

file.write("Python and Bash Assignment\n")
file.write("Name: Samiksha\n")
file.write("Topic: File Handling in Python\n")
file.write("Learning DevOps Programming\n")

file.close()

print("Data written to file successfully!")
