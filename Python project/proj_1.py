import mysql.connector

# Establish a connection to the database
db = mysql.connector.connect(
    host="localhost",
    user="myuser",
    password="mypassword",
    database="school"
)

# Create a cursor object
cursor = db.cursor()

def create_student():
    student_id = input("Enter student ID: ")
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    email = input("Enter email: ")
    phone_number = input("Enter phone number: ")
    date_of_birth = input("Enter date of birth (YYYY-MM-DD): ")

    sql = "INSERT INTO students (student_id, first_name, last_name, email, phone_number, date_of_birth) VALUES (%s, %s, %s, %s, %s, %s)"
    val = (student_id, first_name, last_name, email, phone_number, date_of_birth)

    cursor.execute(sql, val)
    db.commit()
    print("Student created successfully!")

def view_students():
    sql = "SELECT * FROM students"
    cursor.execute(sql)
    results = cursor.fetchall()

    for row in results:
        print("Student ID:", row[0])
        print("First Name:", row[1])
        print("Last Name:", row[2])
        print("Email:", row[3])
        print("Phone Number:", row[4])
        print("Date of Birth:", row[5])
        print("------------------------")

def update_student():
    student_id = input("Enter student ID: ")
    first_name = input("Enter new first name: ")
    last_name = input("Enter new last name: ")
    email = input("Enter new email: ")
    phone_number = input("Enter new phone number: ")
    date_of_birth = input("Enter new date of birth (YYYY-MM-DD): ")

    sql = "UPDATE students SET first_name = %s, last_name = %s, email = %s, phone_number = %s, date_of_birth = %s WHERE student_id = %s"
    val = (first_name, last_name, email, phone_number, date_of_birth, student_id)

    cursor.execute(sql, val)
    db.commit()
    print("Student updated successfully!")

def delete_student():
    student_id = input("Enter student ID: ")

    sql = "DELETE FROM students WHERE student_id = %s"
    val = (student_id,)

    cursor.execute(sql, val)
    db.commit()
    print("Student deleted successfully!")

def main():
    while True:
        print("1. Create Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter your choice: ")
    
        if choice == "1":
            create_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
