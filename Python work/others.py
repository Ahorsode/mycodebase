import mysql.connector
from datetime import datetime, timedelta

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="human_resource_manangement_system")

cursor = db.cursor()


   
def performance_review():
    print("\nHuman Resources Management System (Performance Review)")
    print("1. Add a Review ")
    print("2. View All Review")
    print("3. Update a Review")
    print("4. Delete Review")
    print("5. Search Review")
    print("6. Back to Menu (Others)")
    print("7. Back to Main Admin Menu ")
    print("8. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        review()
        
    elif choice == "2":
        view_review()
        
    elif choice == "3":
        update_review()
        
    elif choice == "4":
        delete_review()
        
        
    elif choice == "5":
        search_review()
        
        
    elif choice == "6":
        main()
        
    elif choice == "7":
        import admin
        
    elif choice == "8":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        performance_review()


def review():
    print("Adds a new employee review to the system.")
      
    Employee_ID = input("Enter Employee ID: ")

    try:
        Performance_Score = int(input("Enter Employee Performance Score (0-100): "))
        if not (0 <= Performance_Score <= 100):
            print("Performance Score must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid performance score. Please enter a number.")
        return

    Comments = input("Enter Comments on Employee Performance: ")

    sql = "INSERT INTO performance_review (Employee_ID, Performance_Score, Comments) VALUES (%s, %s, %s)"
    val = (Employee_ID, Performance_Score, Comments)
    
    try:
        cursor.execute(sql, val)
        db.commit()
        print("Review added successfully!\n")
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")

    performance_review()

def view_review():
    

     cursor.execute("SELECT * FROM performance_review ")
     review = cursor.fetchall()

    
     if not review:
         print("No Review found.\n")
         performance_review()
         return
    
     print("\nReview List:")
     print("Review ID   Employee ID   Performance Score   date   comments  ")
     print("-" * 100)
     for emp in review:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]} \t{emp[4]}\n")
     print()
     performance_review()

def update_review():
    
     pr_id = input("Enter the Review ID to update: ")

     cursor.execute("SELECT * FROM performance_review WHERE Review_ID=%s", (pr_id,))
     review = cursor.fetchone()

     if not review:
         print("Employee not found.\n")
         return



     emp_id = input(f"Enter new Employee ID ({review[1]}): ") or review[1]
     Performance_Score= int(input(f"Enter new Last Name ({review[2]}): ")) or review[2]
     Comments = input(f"Enter new Date of Birth ({review[4]}): ") or review[4]

     query = "UPDATE performance_review SET Employee_ID=%s, Performance_Score=%s, Comments=%s WHERE Review_ID=%s"
     val = ( emp_id,  Performance_Score, Comments, pr_id  )
     
     cursor.execute(query, val)
     db.commit()
     print("Employee updated successfully!\n")
     performance_review()
 
def delete_review():
    """Deletes an employee from the system."""
    emp_id = input("Enter review ID you want to delete: ")
    cursor.execute("DELETE FROM performance_review WHERE Review_ID=%s", (emp_id,))
    db.commit()
    print("Payment deleted successfully!\n")
    
    performance_review()
    
def search_review(): 
     emp_id = input("Enter Employee ID you want to search: ")

     cursor.execute("SELECT * FROM performance_review WHERE Employee_ID=%s", (emp_id,))
     req= cursor.fetchall()

     if not req:
         print("No Request  found.\n")
         performance_review()
         return

     for pay in req:
        print(f"\n\nReview ID : {pay[0]}")
        print(f"Employee ID : {pay[1]}")
        print(f"Performance Score : {pay[2]}")
        print(f"Review Date  : {pay[3]}")
        print(f"Comment : {pay[4]}")

        
     print()
     performance_review() 




   
def department():
    print("\nHuman Resources Management System (Department)")
    print("1. Add a new Department ")
    print("2. View All Department")
    print("3. Update a Department")
    print("4. Delete Department")
    print("5. Search Department")
    print("6. Back to Menu (Others)")
    print("7. Back to Main Admin Menu ")
    print("8. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        add_department()
        
    elif choice == "2":
        view_department()
        
    elif choice == "3":
        update_department()
        
    elif choice == "4":
        delete_department()
        
        
    elif choice == "5":
        search_department()
        
        
    elif choice == "6":
        main()
        
    elif choice == "7":
        import admin
        
    elif choice == "8":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        department()


def add_department():
    print("Adds a new Department  to the system.")
      
    department_id= input("Enter Department ID: ")
    Department_name = input("Enter the Department Name: ")
   

    sql = "INSERT INTO department (Department_ID, Department_Name) VALUES ( %s, %s)"
    val = (department_id, Department_name)
    
    try:
        cursor.execute(sql, val)
        db.commit()
        print("Department added successfully!\n")
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")

    department()

def view_department():
    

     cursor.execute("SELECT * FROM department ")
     dpt = cursor.fetchall()

    
     if not dpt:
         print("No Department found.\n")
         department()
         return
    
     print("Department List:")
     print("Department ID     Department Name")
     print("-" * 50)
     for emp in dpt:
         print(f"{emp[0]}\t{emp[1]}\n")
     print()
     department()
     
def update_department():
    
     dpt_id = input("Enter the Department ID to update: ")

     cursor.execute("SELECT * FROM department WHERE Department_ID=%s", (dpt_id,))
     dpt = cursor.fetchone()

     if not dpt:
         print("Department not found.\n")
         department()
         return



     dep_id = input(f"Enter new Department ID ({dpt[0]}): ") or dpt[0]
     dep_name= input(f"Enter new Department Name ({dpt[1]}): ") or dpt[1]
     
     query = "UPDATE department SET Department_ID=%s, Department_Name=%s WHERE Department_ID=%s"
     val = ( dep_id, dep_name,dpt_id)
     
     cursor.execute(query, val)
     db.commit()
     print("Department updated successfully!\n")
     department()

def delete_department():
    """Deletes an employee from the system."""
    dpt_id = input("Enter Department ID you want to delete: ")
    cursor.execute("DELETE FROM department WHERE Department_ID=%s", (dpt_id,))
    db.commit()
    print("Department deleted successfully!\n")
    
    department()

def search_department(): 
     dpt_id = input("Enter Department ID you want to search: ")

     cursor.execute("SELECT * FROM department WHERE Department_ID=%s", (dpt_id,))
     dpt= cursor.fetchone()

     if not dpt:
         print("No Department  found.\n")
         department()
         return

     
     print(f"\nDepartment ID : {dpt[0]}")
     print(f"Department Name : {dpt[1]}")
       
        
     print()
     department() 


         


def user():
    print("\nHuman Resources Management System (Users)")
    print("1. Add a new User ")
    print("2. View All Users")
    print("3. Update a User")
    print("4. Delete User")
    print("5. Search User")
    print("6. Back to Menu (Others)")
    print("7. Back to Main Admin Menu ")
    print("8. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        add_user()
        
    elif choice == "2":
        view_user()
        
    elif choice == "3":
        update_user()
        
    elif choice == "4":
        delete_user()
        
        
    elif choice == "5":
        search_user()
        
        
    elif choice == "6":
        main()
        
    elif choice == "7":
        import admin
        
    elif choice == "8":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        user()


def add_user():
    print("Adds a new User  to the system.")
      
    emp_id= input("Enter the Employee ID: ")
    password = input("Enter Password: ")
    
    

    sql = "INSERT INTO user_account (Employee_ID ,Password) VALUES ( %s, %s)"
    val = (emp_id, password )
    
    try:
        cursor.execute(sql, val)
        db.commit()
        print("User added successfully!\n")
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")

    user()

def view_user():
    

     cursor.execute("SELECT * FROM user_account ")
     acc = cursor.fetchall()

    
     if not acc:
         print("No User Account found.\n")
         user()
         return
    
     print("Users List:")
     print("User ID  Employee ID   Password")
     print("-" * 50)
     for emp in acc:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\n")
     print()
     user()
   
def update_user():
    
     acc_id = input("Enter the Account ID to update: ")

     cursor.execute("SELECT * FROM user_account WHERE User_ID=%s", (acc_id,))
     acu = cursor.fetchone()

     if not acu:
         print("Account not found.\n")
         user()
         return



     emp_id = input(f"Enter new Employee ID ({acu[1]}): ") or acu[1]
     password= input(f"Enter new Password ({acu[2]}): ") or acu[2]
     
     query = "UPDATE user_account SET Employee_ID=%s, Password=%s WHERE User_ID=%s"
     val = ( emp_id, password,acc_id)
     
     cursor.execute(query, val)
     db.commit()
     print("Account updated successfully!\n")
     user()

def delete_user():
    acc_id = input("Enter Account ID you want to delete: ")
    cursor.execute("DELETE FROM user_position WHERE User_ID=%s", (acc_id,))
    db.commit()
    print("User deleted successfully!\n")
    
    user()

def search_user(): 
     acc_id = input("Enter Account ID you want to search: ")

     cursor.execute("SELECT * FROM user_account WHERE User_ID=%s", (acc_id,))
     dpt= cursor.fetchone()

     if not dpt:
         print("No Account found.\n")
         user()
         return

     
     print(f" Employee ID : {dpt[1]}")
     print(f" Password : {dpt[2]}")
       
        
     print()
     user() 




 
def position():
    print("\nHuman Resources Management System (Position)")
    print("1. Add a new Position ")
    print("2. View All Position")
    print("3. Update a Position")
    print("4. Delete Position")
    print("5. Search Position")
    print("6. Back to Menu (Others)")
    print("7. Back to Main Admin Menu ")
    print("8. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        add_position()
        
    elif choice == "2":
        view_position()
        
    elif choice == "3":
        update_position()
        
    elif choice == "4":
        delete_position()
        
        
    elif choice == "5":
        search_position()
        
        
    elif choice == "6":
        main()
        
    elif choice == "7":
        import admin
        
    elif choice == "8":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        position()


def add_position():
    print("Adds a new Position  to the system.")
      
    pos_id= input("Enter Position ID: ")
    pos_name = input("Enter the Position Title: ")
    department_id= input("Enter Department ID: ")
    salary_garde= input("Enter the Salary Garde : ")
    

    sql = "INSERT INTO position (Position_ID ,Position_Title, Department_ID,Salary_Grade) VALUES ( %s, %s, %s, %s)"
    val = (pos_id, pos_name, department_id,salary_garde )
    
    try:
        cursor.execute(sql, val)
        db.commit()
        print("Position added successfully!\n")
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")

    position()

def view_position():
    

     cursor.execute("SELECT * FROM position ")
     pos = cursor.fetchall()

    
     if not pos:
         print("No Position found.\n")
         position()
         return
    
     print("Position List:")
     print("Position ID     Position Title    Department ID    Salary Grade ")
     print("-" * 50)
     for emp in pos:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\n")
     print()
     position()     
 
def update_position():
    
     pos_id = input("Enter the Position ID to update: ")

     cursor.execute("SELECT * FROM position WHERE Position_ID=%s", (pos_id,))
     pos = cursor.fetchone()

     if not pos:
         print("Position not found.\n")
         position()
         return

     posit_id = input(f"Enter new Position ID ({pos[0]}): ") or pos[0]
     title= input(f"Enter new Position Title   ({pos[1]}): ") or pos[1]
     dep_id = input(f"Enter new Department ID ({pos[2]}): ") or pos[2]
     salary_grade= input(f"Enter new Salary Grade  ({pos[3]}): ") or pos[3]
     
     query = "UPDATE position SET Position_ID=%s, Position_Title=%s, Department_ID=%s, Salary_Grade=%s WHERE Position_ID=%s"
     val = (posit_id,title, dep_id, salary_grade,pos_id)
     
     cursor.execute(query, val)
     db.commit()
     print("Position  updated successfully!\n")
     position()

def search_position(): 
     pos_id = input("Enter Position  ID you want to search: ")

     cursor.execute("SELECT * FROM position WHERE Position_ID=%s", (pos_id,))
     pos= cursor.fetchone()

     if not pos:
         print("No Position  found.\n")
         position()
         return

     
     print(f"Position ID : {pos[0]}")
     print(f"Position Title : {pos[1]}")
     print(f"Department ID : {pos[2]}")
     print(f"Salary Grade : {pos[3]}")
       
        
     print()
     position() 

def delete_position():
    """Deletes an employee from the system."""
    pos_id = input("Enter Position ID you want to delete: ")
    cursor.execute("DELETE FROM position WHERE Position_ID=%s", (pos_id,))
    db.commit()
    print("Position deleted successfully!\n")
    
    position()



   
     
def leave_request():
    print("\nHuman Resources Management System (Leave Request)")
    print("1. View Pending Request ")
    print("2. View All Approved Request")
    print("3. Update Request")
    print("4. Approved Pending Request")
    print("5. Search Request")
    print("6. View all Request")
    print("7. Back to Menu")
    print("8. Back to Main Admin Menu ")
    print("9. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        view_pending()
        
    elif choice == "2":
        view_approved()
        
    elif choice == "3":
        update_request()
        
    elif choice == "4":
        pending()
        
        
    elif choice == "5":
        search_request()
        
        
    elif choice == "6":
        view_request()
        
    elif choice == "7":
        main()
        
        
    elif choice == "8":
        import admin
        
    elif choice == "9":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid Choice! Please Try Again.\n")
        salary()
  

def view_pending():
     pan="Pending"
     cursor.execute("SELECT * FROM leave_request WHERE Status=%s",(pan,))
     pending = cursor.fetchall()

     if not pending:
         print("No pending request  found.\n")
         leave_request()
         return

     print(" Pending Request List:")
     print("ID     Employee_ID  leave type    Starting date   Ending date   Status")
     print("-" * 100)
     for emp in pending:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]}\n")
     print()
     
     cho=input ('Do you want approved all the pending request (Y/N)')
     app='Approved'
     if cho=="Y" or cho=="y" :
         query = "UPDATE leave_request SET Status='Approved' WHERE Status='Pending'"
         cursor.execute(query)
         db.commit()
         print("Employee leave request approved  successfully!\n")
   
     leave_request()

def pending():
     opt=input('Leave Request \n\n1.Approve all Pending Request\n2.Approve Multiple Pending Request\n3.Approve an Employee Request\n4.back to menu \n5.exit....\n\nEnter your Option : ')
     if opt=='1':
         cho=input ('1.Approved All\n2.Reject All \n Enter option : ')
    
         if cho=="1":
            query = "UPDATE leave_request SET Status='Approved' WHERE Status='Pending'"
            cursor.execute(query)
            db.commit()
            print("Employee leave request approved  successfully!\n")
            pending()
            
         elif cho=='2':
             query = "UPDATE leave_request SET Status='Rejected' WHERE Status='Pending'"
             cursor.execute(query)
             db.commit()
             print("Employee leave request rejected  successfully!\n")
             pending()
     
         else:
             print ('invalid option ')
             pending()
             
         pending()
         
     elif opt =='2':
        pan="Pending"
        cursor.execute("SELECT * FROM leave_request WHERE Status=%s",(pan,))
        req = cursor.fetchall()


        if not req:
         print("No Request  found.\n")
         leave_request()
         return

        for pay in req:
            print(f"\n\nRequest ID : {pay[0]}")
            print(f"Employee ID : {pay[1]}")
            print(f"Leave Type: {pay[2]}")
            print(f"Starting Date  : {pay[3]}")
            print(f"Ending date : {pay[4]}")
            print(f"Status  : {pay[5]}")
            ams=pay[0]

            
            cho=input ('1.Approved request \n2.Reject request \n Enter option : ')
    
            if cho=="1":
                cursor.execute("UPDATE leave_request SET Status='Approved' WHERE Leave_ID=%s",(ams,))
                db.commit()
                print("Employee leave request approved  successfully!\n")
                
            elif cho=='2':
                 cursor.execute = ("UPDATE leave_request SET Status='Rejected' WHERE Leave_ID=%s",(ams,))
                 db.commit()
                 print("Employee leave request rejected  successfully!\n")
                 
            else:
                print ('invalid option ')
                pending()
         
     elif opt=='3':
        emp_id = input("Enter Employee ID you want to Approved: ")

        cursor.execute("SELECT * FROM leave_request WHERE Employee_ID=%s", (emp_id,))
        pay= cursor.fetchone()

        if not pay:
            print("No Request  found.\n")
            leave_request()
            return

        
        print(f"\n\nRequest ID : {pay[0]}")
        print(f"Employee ID : {pay[1]}")
        print(f"Leave Type: {pay[2]}")
        print(f"Starting Date  : {pay[3]}")
        print(f"Ending Date : {pay[4]}")
        print(f"Status  : {pay[5]}")
        
        cho=input ('1.Approved All\n2.Reject All \nEnter Option : ')
    
        if cho=="1":
            ams=pay[0]
            cursor.execute ("UPDATE leave_request SET Status='Approved' WHERE Leave_ID=%s",(ams))
            db.commit()
            print("Employee leave request approved  successfully!\n")
        elif cho=='2':
            cursor.execute("UPDATE leave_request SET Status='Rejected' WHERE Leave_ID=%s",(ams))
            db.commit()
            print("Employee leave request rejected  successfully!\n")
        else:
                print ('invalid option ')
                pending()
                
     elif opt=='4':
         leave_request()
    
     elif opt=='5':
         print('exiting..........')
         
     else:
         print('invalid option')
         pending()
             
     leave_request()
        
def update_request():
     
     
    l_id=int(input ('Enter the ID of the Request you want to update: '))
     
    cursor.execute("SELECT * FROM leave_request WHERE Leave_ID=%s", (l_id,))
    req= cursor.fetchone()

    if not req:
         print("Request Id not found.\n")
         leave_request()
         return

     

    print(f"Employee ID  is {req[1]} ")
    print("1.Annual Leave: ")
    print("2.Maternity Leave : ")
    print("3.Study Leave : ")
     
    l_type = input(f"Leave Type [{req[2]}]: ").strip()
    Leave_Type = req[2] 

    if l_type == '1':
        Leave_Type = 'Annual leave'
        duration = 50
    elif l_type == '2':
        Leave_Type = 'Maternity leave'
        duration = 90
    elif l_type == '3':
        Leave_Type = 'Study leave'
        duration = 730
    else:
        
        if Leave_Type == 'Annual leave':
            duration = 50
        elif Leave_Type == 'Maternity leave':
            duration = 90
        elif Leave_Type == 'Study leave':
            duration = 730
        else:
            print("Invalid existing leave type.")
            return

    star_date_input = input(f"Enter new leave starting date [YYYY-MM-DD] or press Enter to keep ({req[3]}): ").strip()
    if star_date_input:
        try:
            from_date = datetime.strptime(star_date_input, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")
            return
    else:
        from_date = req[3] 


    End_Date = from_date + timedelta(days=duration)
    sql = "UPDATE leave_request SET Start_Date=%s, End_Date=%s, Leave_Type=%s WHERE Leave_ID=%s"
    val = ( from_date,End_Date,Leave_Type, l_id )
    
    cursor.execute(sql, val)
    db.commit()
     

    print("leave request updated successfully!\n")
    leave_request()
          
def view_approved():
     app="Approved"
     cursor.execute("SELECT * FROM leave_request WHERE Status=%s",(app,))
     approved = cursor.fetchall()

     if not approved:
         print("No Approved request  found.\n")
         leave_request()
         return

     print(" Approved Request List:")
     print("ID     Employee_ID   Leave Type   Starting Date   Ending Date    Status ")
     print("-" * 100)
     for emp in approved:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]}\n")
     print()
     
     leave_request()

def search_request(): 
     emp_id = input("Enter Employee ID you want to search: ")

     cursor.execute("SELECT * FROM leave_request WHERE Employee_ID=%s", (emp_id,))
     req= cursor.fetchall()

     if not req:
         print("No Request  found.\n")
         leave_request()
         return

     for pay in req:
        print(f"\n\nRequest ID : {pay[0]}")
        print(f"Employee ID : {pay[1]}")
        print(f"Leave Type: {pay[2]}")
        print(f"Starting Date  : {pay[3]}")
        print(f"Ending Date : {pay[4]}")
        print(f"Status  : {pay[5]}")
        
     print()
     leave_request() 
    
def view_request():
    

     cursor.execute("SELECT * FROM leave_request")
     req = cursor.fetchall()

    
     if not req:
         print("No Payment found.\n")
         leave_request()
         return
    
     print(" leave request List:")
     print("ID     Employee_ID     Base_Salary   Bonuses   Deductions    Net_Salary  Payment_Date")
     print("-" * 100)
     for emp in req:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]}\n")
     print()
     leave_request()




   
def salary():
    print("\nHuman Resources Management System (Salaries)")
    print("1. Make Payment ")
    print("2. View All Payment")
    print("3. Update Payment")
    print("4. Delete Payment")
    print("5. Search Payment")
    print("6. Back to Menu")
    print("7. Back to Main Admin Menu ")
    print("8. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        payment()
        
    elif choice == "2":
        view_payment()
        
    elif choice == "3":
        update_payment()
        
    elif choice == "4":
        delete_payment()
        
        
    elif choice == "5":
        search_payment()
        
        
    elif choice == "6":
        main()
        
    elif choice == "7":
        import admin
        
    elif choice == "8":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        salary()

    
def payment():
     """Adds a new employee to the system."""
   
     Employee_ID = input("Enter Employee ID: ")
     Bonuses =int( input("Enter Employee Bonuses: "))
     Deductions	 =int( input("Enter Employee Deductions: "))
     cursor.execute("SELECT Position_ID FROM employee WHERE Employee_ID=%s", (Employee_ID,))
     p_id = cursor.fetchone()
     in_date=datetime.now().strftime('%Y-%m-%d')
     
    
     
     cursor.execute("SELECT Salary_Grade FROM position WHERE Position_ID=%s", (p_id[0],))
     Base_Salary = cursor.fetchone()
     
     base_salary_int = int(Base_Salary[0])
     month_salary=base_salary_int/12
     Net_Salary = month_salary + Bonuses - Deductions 
     bas_sal=float(month_salary)
     bon=float(Bonuses)
     ded=float(Deductions)
     net_salary=float(Net_Salary)

     sql = "INSERT INTO salary ( Employee_ID, Base_Salary, Bonuses, Deductions, Net_Salary, Payment_Date) VALUES (%s, %s, %s, %s, %s, %s)"
     val = (Employee_ID,bas_sal, bon, ded, net_salary, in_date )
    
     cursor.execute(sql, val)
     db.commit()

     print("Employee added successfully!\n")
     salary()
    
def view_payment():
    

     cursor.execute("SELECT * FROM salary")
     salry = cursor.fetchall()

    
     if not salry:
         print("No Payment found.\n")
         return
    
     print(" Payment List:")
     print("ID     Employee_ID     Base_Salary   Bonuses   Deductions    Net_Salary  Payment_Date")
     print("-" * 100)
     for emp in salry:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]}\t{emp[6]}\n")
     print()
     salary()

def update_payment():
     

     sly_id = input("Enter Payment ID you want to update: ")

     cursor.execute("SELECT * FROM salary WHERE Salary_ID=%s", (sly_id,))
     pay= cursor.fetchone()

     if not pay:
         print("Employee not found.\n")
         salary()
         return

     

     Employee_ID = input(f"Enter new Employee ID  or {pay[1]} ") or pay[1]
     Bonuses =float( input(f"Enter new  Bonuses or ({pay[3]}) ")) or pay[3]
     Deductions	 =float( input(f"Enter new Deductions or ({pay[4]}) "))  or pay[4]
     cursor.execute("SELECT Position_ID FROM employee WHERE Employee_ID=%s", (Employee_ID,))
     p_id = cursor.fetchone()
     in_date=datetime.now().strftime('%Y-%m-%d')
     
    
     
     cursor.execute("SELECT Salary_Grade FROM position WHERE Position_ID=%s", (p_id[0],))
     Base_Salary = cursor.fetchone()
     
     base_salary_int = int(Base_Salary[0])
     month_salary=base_salary_int/12
     Net_Salary = month_salary + Bonuses - Deductions 
     bas_sal=float(month_salary)
     bon=float(Bonuses)
     ded=float(Deductions)
     net_salary=float(Net_Salary)

     sql = "UPDATE   salary SET Employee_ID=%s, Base_Salary=%s, Bonuses=%s, Deductions=%s, Net_Salary=%s, Payment_Date=%s WHERE Salary_ID=%s"
     val = (Employee_ID,bas_sal, bon, ded, net_salary, in_date, sly_id )
    
     cursor.execute(sql, val)
     db.commit()
     

     
     print("Payment updated successfully!\n")
     salary()

def delete_payment():
    """Deletes an employee from the system."""
    emp_id = input("Enter Payment ID you want to delete: ")
    cursor.execute("DELETE FROM salary WHERE Salary_ID=%s", (emp_id,))
    db.commit()
    print("Payment deleted successfully!\n")
    
    salary()
    
def search_payment():
     

     sly_id = input("Enter Payment ID you want to search: ")

     cursor.execute("SELECT * FROM salary WHERE Salary_ID=%s", (sly_id,))
     pay= cursor.fetchone()

     if not pay:
         print("Payment not found.\n")
         salary()
         return


     print(f"\n\nPayment ID : {pay[0]}")
     print(f"Employee ID : {pay[1]}")
     print(f"Base Salary: {pay[2]}")
     print(f"Bonuses  : {pay[3]}")
     print(f"Deductions : {pay[4]}")
     print(f"Net Salary  : {pay[5]}")
     print(f"Payment Date : {pay[6]}\n\n")

     
     salary() 
     




def attendance():
    print("\nHuman Resources Management System (Attendance)")
    print("1. View Attendance for Today ")
    print("2. Search for Attendance With a Range of Date ")
    print("3. Search for Attendance With a  Date ")
    print("4. Search for Attendance for Employee ")
    print("5. View All Attendance ")
    print("6. Back to Menu")
    print("7. Back to Main Admin Menu ")
    print("8. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        attendance_today()
        
    elif choice == "2":
        attendance_range()
        
    elif choice == "3":
        attendance_date()
        
    elif choice == "4":
        attendance_emp()
        
        
    elif choice == "5":
        attendance_all()
        
        
    elif choice == "6":
        main()
        
    elif choice == "7":
        import admin
        
    elif choice == "8":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        attendance()  


def attendance_today():
     

     in_date=datetime.now().strftime('%Y-%m-%d')

     cursor.execute("SELECT * FROM attendance WHERE Date=%s", (in_date,))
     att= cursor.fetchall()

     if not att:
         print("Payment not found.\n")
         attendance()
         return

     print(" Payment List:")
     print("Attendance ID     Employee_ID     Date   Time   Status  ")
     print("-" * 100)
     for emp in att:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\n")
     print()
     
     attendance() 
        
def attendance_range():
     

     s_date = input("Enter Starting date: ")
     e_date = input("Enter Ending date: ")
     
     s_date=datetime.strptime(s_date, "%Y-%m-%d")
     e_date=datetime.strptime(e_date, "%Y-%m-%d")

     cursor.execute("SELECT * FROM attendance WHERE  Date BETWEEN %s and %s", (s_date, e_date))
     att= cursor.fetchall()

     if not att:
         print("No attendance found.\n")
         attendance()
         return

     print("Attendance List:")
     print("Attendance ID     Employee_ID     Date   Time   Status  ")
     print("-" * 100)
     for emp in att:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\n")
     print()
     
     attendance()
     
def attendance_date():
     

     date = input("Enter Date you want to search: ")
     in_date=datetime.strptime(date, "%Y-%m-%d")

     cursor.execute("SELECT * FROM attendance WHERE Date=%s", (in_date,))
     att= cursor.fetchall()

     if not att:
         print("No attendance found.\n")
         attendance()
         return

     print("Attendance List:")
     print("Attendance ID     Employee_ID     date   time   status  ")
     print("-" * 100)
     for emp in att:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\n")
     print()
     
     attendance()
         
def attendance_emp():
     

     emp = input("Enter the Employee ID attendance list  you want to search: ")

     cursor.execute("SELECT * FROM attendance WHERE Employee_ID=%s", (emp,))
     att= cursor.fetchall()

     if not att:
         print("NO Attendance found.\n")
         attendance()
         return

     print("Attendance List:")
     print("Attendance ID     Employee_ID     date   time   status  ")
     print("-" * 100)
     for emp in att:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\n")
     print()
     
     attendance()
     
def attendance_all():
     

     cursor.execute("SELECT * FROM attendance")
     att= cursor.fetchall()

     if not att:
         print("No Attendance  found.\n")
         attendance()
         return

     print("Attendance List:")
     print("Attendance ID     Employee_ID     date   time   status  ")
     print("-" * 100)
     for emp in att:
         print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\n")
     print()

     
     attendance()  
   
   


def main():
    print("\nHuman Resources Management System (Others)")
    print("1. Salaries")
    print("2. Performance_Review")
    print("3. Attendance")
    print("4. Position")
    print("5. Leave Request")
    print("6. Department")
    print("7. User_Account")
    print("8. Back to Main Menu")
    print("9. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        salary()
        
    elif choice == "2":
        performance_review()
        
    elif choice == "3":
        attendance()
        
    elif choice == "4":
        position()
        
    elif choice == "5":
        leave_request()
           
    elif choice == "6":
        department()
        
    elif choice == "7":
        user()
        
    elif choice == "8":
        import admin
        
    elif choice == "9":
        print("Exiting system. Goodbye!")
        
   
    
    else:
        print("Invalid choice! Please Try Again.\n")
        main()

    
      
main()

