import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="HRMS")

cursor = db.cursor()


# DB_CONFIG = {
#     "host": "localhost",
#     "user": "root",  
#     "password": "",  
#     "database": "HRMS"
# }

# def connect_db():
#     """Connects to the MySQL database."""
#     return mysql.connector.connect(**DB_CONFIG)

# def create_table():
#     """Creates the employees table if it doesn't exist."""
#     conn = connect_db()
#     cursor = conn.cursor()
#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS employees (
#             ID VARCHAR(10) PRIMARY KEY,
#             Name VARCHAR(100) NOT NULL,
#             Department VARCHAR(100) NOT NULL,
#             Position VARCHAR(100) NOT NULL,
#             Salary DECIMAL(10,2) NOT NULL
#         )
#     """)
#     conn.commit()
#     conn.close()

def add_employee():
     """Adds a new employee to the system."""

     emp_id = input("Enter Employee ID: ")
     F_name = input("Enter Employee Name: ")
     L_name = input("Enter Employee Name: ")
     department = input("Enter Department: ")
     position = input("Enter Position: ")
     salary = input("Enter Salary: ")
     
     sex = input("Enter Employee sex: ")
     Address = input("Enter Employee address: ")
     number = input("Enter employee contact: ")
     D_O_B = input("Enter date of birth: ")
     H_D = input("Enter hire date: ")
     email = input("Enter hire date: ")

     sql = "INSERT INTO employees (Employee_ID, First_Name, Last_Name, Department_ID, Position_ID, Salary, Gender, Address, Contact_Number, Date_of_Birth, Hire_Date, Email) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
     val = (emp_id, F_name, L_name, department, position, salary, sex, Address, number, D_O_B, H_D, email)
    
     cursor.execute(sql, val)
     db.commit()

     print("Employee added successfully!\n")
     
add_employee()

# def view_employees():
#     """Displays all employees in the system."""
#     conn = connect_db()
#     cursor = conn.cursor()

#     cursor.execute("SELECT * FROM employees")
#     employees = cursor.fetchall()

#     conn.close()

#     if not employees:
#         print("No employees found.\n")
#         return
    
#     print("\nEmployee List:")
#     print("ID\tName\tDepartment\tPosition\tSalary")
#     print("-" * 50)
#     for emp in employees:
#         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}")
#     print()

# def update_employee():
#     """Updates an employee's details."""
#     conn = connect_db()
#     cursor = conn.cursor()

#     emp_id = input("Enter Employee ID to update: ")

#     cursor.execute("SELECT * FROM employees WHERE ID=%s", (emp_id,))
#     employee = cursor.fetchone()

#     if not employee:
#         print("Employee not found.\n")
#         return

#     name = input(f"Enter new Name ({employee[1]}): ") or employee[1]
#     department = input(f"Enter new Department ({employee[2]}): ") or employee[2]
#     position = input(f"Enter new Position ({employee[3]}): ") or employee[3]
#     salary = input(f"Enter new Salary ({employee[4]}): ") or employee[4]

#     query = "UPDATE employees SET Name=%s, Department=%s, Position=%s, Salary=%s WHERE ID=%s"
#     values = (name, department, position, salary, emp_id)
    
#     cursor.execute(query, values)
#     conn.commit()
#     conn.close()

#     print("Employee updated successfully!\n")

# def delete_employee():
#     """Deletes an employee from the system."""
#     conn = connect_db()
#     cursor = conn.cursor()

#     emp_id = input("Enter Employee ID to delete: ")

#     cursor.execute("DELETE FROM employees WHERE ID=%s", (emp_id,))
    
#     conn.commit()
#     conn.close()

#     print("Employee deleted successfully!\n")

# def main():
#     create_table()

#     while True:
#         print("\nHuman Resources Management System")
#         print("1. Add Employee")
#         print("2. View Employees")
#         print("3. Update Employee")
#         print("4. Delete Employee")
#         print("5. Exit")

#         choice = input("Enter your choice: ")
#         if choice == "1":
#             add_employee()
#         elif choice == "2":
#             view_employees()
#         elif choice == "3":
#             update_employee()
#         elif choice == "4":
#             delete_employee()
#         elif choice == "5":
#             print("Exiting system. Goodbye!")
#             break
#         else:
#             print("Invalid choice! Please try again.\n")

# if __name__ == "__main__":
#     main()
