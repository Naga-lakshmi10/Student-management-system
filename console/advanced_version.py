import sqlite3
import csv

# Database connection
connection = sqlite3.connect("./database/student.db")
cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
id TEXT PRIMARY KEY,
name TEXT NOT NULL,
marks INTEGER NOT NULL
)
""")
connection.commit()


# Grade calculation
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


# Add student
def add_student():
    sid = input("Enter student ID: ")
    name = input("Enter student name: ")

    try:
        marks = int(input("Enter marks (0-100): "))
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100")
            return
    except ValueError:
        print("Marks must be a number")
        return

    try:
        cursor.execute("INSERT INTO students VALUES(?,?,?)",(sid,name,marks))
        connection.commit()
        print("Student added successfully")
    except sqlite3.IntegrityError:
        print("Student ID already exists")


# View students
def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    if not rows:
        print("No students found")
        return

    print("\n------ STUDENT LIST ------")
    print("{:<10} {:<20} {:<10} {:<5}".format("ID","Name","Marks","Grade"))

    for row in rows:
        grade = calculate_grade(row[2])
        print("{:<10} {:<20} {:<10} {:<5}".format(row[0],row[1],row[2],grade))


# Search by ID
def search_student():
    sid = input("Enter student ID: ")

    cursor.execute("SELECT * FROM students WHERE id=?", (sid,))
    row = cursor.fetchone()

    if row:
        grade = calculate_grade(row[2])
        print("\nStudent Found")
        print("ID:",row[0])
        print("Name:",row[1])
        print("Marks:",row[2])
        print("Grade:",grade)
    else:
        print("Student not found")


# Search by Name
def search_by_name():
    name = input("Enter name to search: ")

    cursor.execute("SELECT * FROM students WHERE name LIKE ?",('%'+name+'%',))
    rows = cursor.fetchall()

    if not rows:
        print("No students found")
        return

    print("\n--- SEARCH RESULTS ---")
    print("{:<10} {:<20} {:<10} {:<5}".format("ID","Name","Marks","Grade"))

    for row in rows:
        grade = calculate_grade(row[2])
        print("{:<10} {:<20} {:<10} {:<5}".format(row[0],row[1],row[2],grade))


# Update student
def update_student():
    sid = input("Enter student ID to update: ")

    cursor.execute("SELECT * FROM students WHERE id=?", (sid,))
    if not cursor.fetchone():
        print("Student not found")
        return

    name = input("Enter new name: ")

    try:
        marks = int(input("Enter new marks (0-100): "))
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100")
            return
    except ValueError:
        print("Marks must be a number")
        return

    cursor.execute("UPDATE students SET name=?,marks=? WHERE id=?",(name,marks,sid))
    connection.commit()

    print("Student updated successfully")


# Delete by ID
def delete_student():
    sid = input("Enter student ID to delete: ")

    confirm = input("Are you sure you want to delete? (y/n): ")

    if confirm.lower() != "y":
        print("Delete cancelled")
        return

    cursor.execute("DELETE FROM students WHERE id=?", (sid,))
    connection.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully")
    else:
        print("Student not found")


# Delete by Name (Professional method)
def delete_by_name():
    name = input("Enter student name to search for deletion: ")

    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()

    if not rows:
        print("No students found with this name")
        return

    print("\nMatching Students")
    print("{:<10} {:<20} {:<10} {:<5}".format("ID","Name","Marks","Grade"))

    for row in rows:
        grade = calculate_grade(row[2])
        print("{:<10} {:<20} {:<10} {:<5}".format(row[0],row[1],row[2],grade))

    sid = input("\nEnter ID of student to delete: ")

    cursor.execute("DELETE FROM students WHERE id=?", (sid,))
    connection.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully")
    else:
        print("Invalid ID")

# Show topper
def show_topper():
    cursor.execute("SELECT MAX(marks) FROM students")
    max_marks = cursor.fetchone()[0]

    if max_marks is None:
        print("No students found")
        return

    cursor.execute("SELECT * FROM students WHERE marks=?", (max_marks,))
    rows = cursor.fetchall()

    print("\n---- TOPPER(S) ----")
    print("{:<10} {:<20} {:<10} {:<5}".format("ID","Name","Marks","Grade"))

    for row in rows:
        grade = calculate_grade(row[2])
        print("{:<10} {:<20} {:<10} {:<5}".format(row[0],row[1],row[2],grade))


# Sort students
def sort_students():
    cursor.execute("SELECT * FROM students ORDER BY marks DESC")
    rows = cursor.fetchall()

    if not rows:
        print("No students found")
        return

    print("\n--- STUDENTS SORTED BY MARKS ---")
    print("{:<10} {:<20} {:<10} {:<5}".format("ID","Name","Marks","Grade"))

    for row in rows:
        grade = calculate_grade(row[2])
        print("{:<10} {:<20} {:<10} {:<5}".format(row[0],row[1],row[2],grade))


# Average marks
def show_average():
    cursor.execute("SELECT AVG(marks) FROM students")
    avg = cursor.fetchone()[0]

    if avg is None:
        print("No students found")
    else:
        print("Average Marks:", round(avg,2))


# Student count
def student_count():
    cursor.execute("SELECT COUNT(*) FROM students")
    count = cursor.fetchone()[0]

    print("Total Students:",count)


# Grade statistics
def grade_statistics():
    cursor.execute("SELECT marks FROM students")
    rows = cursor.fetchall()

    grades = {"A":0,"B":0,"C":0,"D":0,"F":0}

    for row in rows:
        grade = calculate_grade(row[0])
        grades[grade] += 1

    print("\n--- GRADE STATISTICS ---")
    for g in grades:
        print(g,":",grades[g])


# Export CSV
def export_csv():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    with open("exports/students.csv","w",newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID","Name","Marks"])
        writer.writerows(rows)

    print("Data exported to students.csv")


# Menu
def menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student by ID")
    print("4. Search Student by Name")
    print("5. Update Student")
    print("6. Delete Student by ID")
    print("7. Delete Student by Name")
    print("8. Show Topper")
    print("9. Sort Students by Marks")
    print("10. Show Average Marks")
    print("11. Student Count")
    print("12. Grade Statistics")
    print("13. Export to CSV")
    print("14. Exit")


# Main loop
while True:

    menu()
    choice = input("Choose an option: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        search_by_name()

    elif choice == "5":
        update_student()

    elif choice == "6":
        delete_student()

    elif choice == "7":
        delete_by_name()

    elif choice == "8":
        show_topper()

    elif choice == "9":
        sort_students()

    elif choice == "10":
        show_average()

    elif choice == "11":
        student_count()

    elif choice == "12":
        grade_statistics()

    elif choice == "13":
        export_csv()

    elif choice == "14":
        connection.close()
        print("Program closed")
        break

    else:
        print("Invalid choice") 