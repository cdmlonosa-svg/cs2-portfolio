# Problem 2: Classroom Attendance Counter

# This creates a heading with the words "Classroom Attendance Counter".
print("Classroom Attendance Counter")

# This creates a list named attendance with "Present", "Absent", "Present", "Present", "Absent", and "Present"
attendance = ["Present", "Absent", "Present",
    "Present", "Absent", "Present"]

# This starts the student numbering at 1.
student_num = 1

# This creates a for loop that goes through every status in the list attendance
for status in attendance:
    # This displays the student number and status.
    print(f"Student {student_num}: {status}")
    # This adds 1 to student_num for the next student.
    student_num += 1



# This counts the number of times "Present" appears in the list.
present_count = attendance.count("Present")
# This counts the number of times "Absent" appears in the list.
absent_count = attendance.count("Absent")
# This calculates the total number of students in the list.
total_students = len(attendance)

# This displays a blank space.
print()

# This displays a heading with the words "Attendance Summary:"
print("Attendance Summary")
# This displays the total number of students.
print(f"Total Students: {total_students}")
# This displays the number of students that are present.
print(f"Present: {present_count}")
# This displays the number of students that are absent.
print(f"Absent: {absent_count}")
