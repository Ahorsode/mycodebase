import mysql.connector

# Database connection settings
DB_CONFIG = {
    "host": "localhost",
    "user": "root",  # Default user for XAMPP
    "password": "",  # No password by default
    "database": "HRMS"
}

def connect_db():
    """Connects to the MySQL database."""
    return mysql.connector.connect(**DB_CONFIG)


def add_employee():
    """Adds a new employee to the system."""
    conn = connect_db()
    cursor = conn.cursor()

    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    position = input("Enter Position: ")
    salary = input("Enter Salary: ")

    query = "INSERT INTO employees (ID, Name, Department, Position, Salary) VALUES (%s, %s, %s, %s, %s)"
    values = (emp_id, name, department, position, salary)
    
    cursor.execute(query, values)
    conn.commit()
    conn.close()

    print("Employee added successfully!\n")

def view_employees():
    """Displays all employees in the system."""
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()

    conn.close()

    if not employees:
        print("No employees found.\n")
        return
    
    print("\nEmployee List:")
    print("ID\tName\tDepartment\tPosition\tSalary")
    print("-" * 50)
    for emp in employees:
        print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}")
    print()

def update_employee():
    """Updates an employee's details."""
    conn = connect_db()
    cursor = conn.cursor()

    emp_id = input("Enter Employee ID to update: ")

    cursor.execute("SELECT * FROM employees WHERE ID=%s", (emp_id,))
    employee = cursor.fetchone()

    if not employee:
        print("Employee not found.\n")
        return

    name = input(f"Enter new Name ({employee[1]}): ") or employee[1]
    department = input(f"Enter new Department ({employee[2]}): ") or employee[2]
    position = input(f"Enter new Position ({employee[3]}): ") or employee[3]
    salary = input(f"Enter new Salary ({employee[4]}): ") or employee[4]

    query = "UPDATE employees SET Name=%s, Department=%s, Position=%s, Salary=%s WHERE ID=%s"
    values = (name, department, position, salary, emp_id)
    
    cursor.execute(query, values)
    conn.commit()
    conn.close()

    print("Employee updated successfully!\n")

def delete_employee():
    """Deletes an employee from the system."""
    conn = connect_db()
    cursor = conn.cursor()

    emp_id = input("Enter Employee ID to delete: ")

    cursor.execute("DELETE FROM employees WHERE ID=%s", (emp_id,))
    
    conn.commit()
    conn.close()

    print("Employee deleted successfully!\n")

def main():


    while True:
        print("\nHuman Resources Management System")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
