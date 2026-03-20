import sqlite3
connection=sqlite3.connect("./database/student.db")
cursor=connection.cursor()
cursor.execute("""
               CREATE TABLE IF NOT EXISTS students(
               id TEXT PRIMARY KEY, 
               name TEXT NOT NULL,
               marks INTEGER NOT NULL)""")
connection.commit()
def add_students():
    sid=input("enter the student id: ")
    name=input("enter the student name: ")
    marks=input("enter the marks ofnthe students: ")
    try:
        cursor.execute("INSERT INTO students VALUES(?,?,?)",(sid,name,marks))
        connection.commit()
        print("student added successfully")
    except sqlite3.IntegrityError:
        print("student id already exists")

def view_students():
    cursor.execute("SELECT *FROM students")
    rows=cursor.fetchall()
    if not rows:
        print("no students found")
        return
    print("\n------- STUDENT LIST-------")
    for row in rows:
        print(f"ID:{row[0]} |   Name: {row[1]}  |   Marks: {row[2]}") 
def search_students():
    sid=input("enter student id to search: ")
    cursor.execute("SELECT *FROM students WHERE id=?" ,(sid,))
    row=cursor.fetchone()
    if row:
        print(f"Found -> ID: {row[0]} ,name: {row[1]} ,marks: {row[2]}")
    else:
        print("student not found")
def update_students():
    sid=input("enter the student id to update: ")
    cursor.execute("SELECT * FROM students WHERE id=?", (sid,))
    
    if not cursor.fetchone():
        print("student not found.")
        return
    
    name=input("enter new name: ")
    marks=input("enter new marks: ")
    
    cursor.execute("UPDATE students SET name=?, marks=? WHERE id=?", (name, marks, sid))
    connection.commit()
    print("student updated successfully")
def delete_students():
    sid=input("entr the student id to delete: ")
    cursor.execute("DELETE FROM students WHERE id=?",(sid,))
    connection.commit()
    if cursor.rowcount>0:
        print("student deleted successfully")
    else:
        print("student not found")

def menu():
    print("\n STUDENT MANAGEMENT SYSTEM" )
    print("1. Add student")
    print("2. View student")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Exit ")
while True:
    menu()
    choice=input("choose an option: ")
    if choice=="1":
        add_students()
    elif choice=="2":
        view_students()
    elif choice=="3":
        search_students()
    elif choice=="4":
        update_students()
    elif choice=="5":
        delete_students()
    elif choice=="6":
        connection.close()
        print("Exiting the program")
        break
    else:
        print("Invalid choice.Try again")


    