import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="human_resource_manangement_system")

cursor = db.cursor()


def add_employee():
     """Adds a new employee to the system."""
   
     Employee_ID = input("Enter Employee ID: ")
     First_Name = input("Enter Employee First Name: ")
     Last_Name = input("Enter Employee Last Name: ")
     Gender = input("Enter Gender: ")
     Date_of_Birth = input("Enter  Data of Birth: ")
     Address= input("Enter Address: ")
     Contact_Number = input("Enter Contact Number: ")
     Department_ID = input("Enter Department ID: ")
     Hire_Date = input("Enter  Hire Date: ")
     Position_ID = input("Enter Position ID: ")
     Email = input("Enter Email: ")



     sql = "INSERT INTO employee ( Employee_ID, First_Name, Last_Name,  Gender, Date_of_Birth, Address, Contact_Number,Department_ID,Hire_Date, Position_ID,Email ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s,%s, %s, %s)"
     val = (Employee_ID, First_Name, Last_Name,  Gender, Date_of_Birth, Address, Contact_Number,Department_ID,Hire_Date, Position_ID,Email )
    
     cursor.execute(sql, val)
     db.commit()

     print("Employee added successfully!\n")
     main()
    




def view_employees():
    

     cursor.execute("SELECT * FROM employee")
     employee = cursor.fetchall()

    
     if not employee:
         print("No employees found.\n")
         return
    
     print("\nEmployee List:")
     print("ID             \tName        \tDepartment   \tPosition   \tSalary")
     print("-" * 100)
     for emp in employee:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]}\t{emp[6]}\t{emp[7]}\t{emp[8]}\t{emp[9]}\t{emp[10]}\n")
     print()
     main()

#view_employees()
def update_employee():
     

     emp_id = input("Enter Employee ID to update: ")

     cursor.execute("SELECT * FROM employee WHERE Employee_ID=%s", (emp_id,))
     employee = cursor.fetchone()

     if not employee:
         print("Employee not found.\n")
         return



     First_Name = input(f"Enter new First Name ({employee[1]}): ") or employee[1]
     Last_Name = input(f"Enter new Last Name ({employee[2]}): ") or employee[2]
     Date_of_Birth = input(f"Enter new Date of Birth ({employee[3]}): ") or employee[3]
     Gender =input(f"Enter new Gender ({employee[4]}): ") or employee[4]
     Contact_Number = input(f"Enter new Contact Number ({employee[5]}): ") or employee[5]
     Email = input(f"Enter new Email ({employee[6]}): ") or employee[6]
     Address= input(f"Enter new Address ({employee[7]}): ") or employee[7] 
     Department_ID = input(f"Enter new Department ID ({employee[8]}): ") or employee[8]
     Position_ID = input(f"Enter new Position ID ({employee[9]}): ") or employee[9]
     Hire_Date = input(f"Enter new Hire Date ({employee[10]}): ") or employee[10]
     

     query = "UPDATE employee SET First_Name=%s, Last_Name=%s, Date_of_Birth=%s, Gender=%s,  Contact_Number=%s, Email=%s, Address=%s, Department_ID=%s, Position_ID=%s, Hire_Date=%s WHERE Employee_ID=%s"
     val = ( First_Name, Last_Name, Date_of_Birth, Gender, Contact_Number, Email, Address, Department_ID, Position_ID, Hire_Date, emp_id )
     
     cursor.execute(query, val)
     db.commit()
     print("Employee updated successfully!\n")
     main()



def delete_employee():
    """Deletes an employee from the system."""
    emp_id = input("Enter Employee ID to delete: ")
    cursor.execute("DELETE FROM employee WHERE Employee_ID=%s", (emp_id,))
    db.commit()
    print("Employee deleted successfully!\n")
    
    main()
    


def main():
    print("\nHuman Resources Management System")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Others")
    print("6. Exit")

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
        import others
        
    elif choice == "6":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please try again.\n")
        main()

    

    
       
main()
