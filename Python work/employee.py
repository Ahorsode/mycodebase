import mysql.connector
import data
from datetime import datetime, timedelta

emp_id=data.name


db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="human_resource_manangement_system")

cursor = db.cursor()



def leave_request():
     """Adds a new employee to the system."""
   
     
     
     print("1.Annual Leave: ")
     print("2.Maternity Leave : ")
     print("3.Study Leave : ")
     
     l_type= input("Select The leave type : ")
     
     if l_type=='1':
         Leave_Type='Annual leave'
         duion=int(50)
         
     elif l_type=='2':
         Leave_Type='Maternity leave'
         duion=int(90)
     
     elif l_type=='3':
         Leave_Type='Study leave'
         duion=int(730)    
        
     start_date = input("Enter Employee leave start date : ")
     
     from_date=datetime.strptime(start_date, "%Y-%m-%d")
     
     End_Date =from_date + timedelta(days=duion)
     
     print(End_Date)
    


     sql = "INSERT INTO leave_request ( Employee_ID, Start_Date, End_Date,  Leave_Type ) VALUES (%s, %s, %s, %s)"
     val = (emp_id, start_date,End_Date,Leave_Type,)
    
     cursor.execute(sql, val)
     db.commit()

     print("Employee leave request added successfully!\n")
     main()
     

def attendance():
     """Adds a new employee to the system."""
     #emp_id=data.name
     #in_time=datetime.now().strftime('%H:%M:%S')
     in_date=datetime.now().strftime('%Y-%m-%d')
     
     
   
     print("\nHuman Resources Management System")
     print("1. Check-In")
     print("2. Check-Out")
     
     opt=input('Enter you option: ')
     
     if opt=='1':
         
         status='Check-In'
         sql = "INSERT INTO attendance ( Employee_ID,Date,Status ) VALUES (%s,%s,%s)"
         val = (emp_id,in_date,status )
    
         cursor.execute(sql, val)
         db.commit()
         print("Employee Check-In successfully!\n")
         
     elif opt=='2':
         
         status='Check-Out'
         sql = "INSERT INTO attendance ( Employee_ID,Date,Status ) VALUES (%s,%s,%s)"
         val = (emp_id,in_date,status )
    
         cursor.execute(sql, val)
         db.commit()
         print("Employee Check-Out successfully!\n")
   
     else:
        print("Invalid choice! Please try again.\n")
        attendance()


     
     main()
    




def view_employees():
     
     
     #emp_id=data.name
     cursor.execute("SELECT * FROM employee WHERE Employee_ID=%s", (emp_id,))
     emp = cursor.fetchone()
     
     print("\nEmployee Detail:")
     print("ID             \tName        \tDepartment   \tPosition   \tSalary")
     print("-" * 100)
     
     print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]}\t{emp[6]}\t{emp[7]}\t{emp[8]}\t{emp[9]}\t{emp[10]}\n")
     print()
     main()
     
     
     
def Performance():
     
     
     #emp_id=data.name
     cursor.execute("SELECT * FROM performance_review WHERE Employee_ID=%s", (emp_id,))
     emp = cursor.fetchone()
     
     if not emp:
         print("No Performance Review found.\n")
         main()
         return
        
    
     print("\nEmployee Performance Review")
    
     print("-" * 100)
     
     print(f"{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]}\n")
    
     main()
     
     
     
     
     
     

def main():
    
    #emp_id=data.name
    cursor.execute("SELECT * FROM employee WHERE Employee_ID=%s", (emp_id,))
    emp = cursor.fetchone()
    
    
    print(f"\nWelcome {emp[1]} {emp[2]} ")
    print("1. Check-In/Out")
    print("2. View My Detail")
    print("3. Leave Request ")
    print("4. Annual  Performance Review ")
    print("5. Exit.....")

    choice = input("Enter your choice: ")
    if choice == "1":
        attendance()
        
    elif choice == "2":
        view_employees()
        
    elif choice == "3":
        leave_request()
        
    elif choice == "4":
        Performance()
         
    elif choice == "5":
        print("Exit Successfully. !")
    
    else:
        print("Invalid choice! Please try again.\n")
        main()

    

    
       
main()
