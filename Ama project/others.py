import mysql.connector
from datetime import datetime
from datetime import datetime, timedelta

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="EMS"
)

cursor = db.cursor()


def attendance():
    print("\nHEVENT MANAGEMENT SYSTEM(Attendance)")
    print("1. View Attendance for Today") 
    print("2. Search for Attendance an Event ")
    print("3. Search for Attendance With a  Date ")
    print("4. View All Attendance ")
    print("5. Back to Menu(others)")
    print("6. Back to Main Admin Menu")
    print("7. Exit.....")

    choice = input("Enter your choice: ")
    if choice == "1":
        attendance_today()
        
    elif choice == "2":
        attendance_emp()
        
    elif choice == "3":
        attendance_date()
        
        
    elif choice == "4":
        attendance_all()
        
        
    elif choice == "5":
        main()
        
    elif choice == "6":
        import admin
        
    elif choice == "7":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        attendance()  


def attendance_today():
     

     in_date=datetime.now().strftime('%Y-%m-%d')

     cursor.execute("SELECT * FROM attendance WHERE date=%s", (in_date,))
     att= cursor.fetchall()

     if not att:
         print("Atendance for today is empty.")
         attendance()
         return

     print("Atendance List:")
     print("Attendance ID     Event_ID     User Name  Seat Number    Time    Date  Status  ")
     print("-" * 100)
     for emp in att:
         print(f" {emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]} \n{emp[6]}\n")
     print()
     
     attendance() 
 
     
def attendance_date():
     

     date = input("Enter Date you want to search: ")
     in_date=datetime.strptime(date, "%Y-%m-%d")

     cursor.execute("SELECT * FROM attendance WHERE time=%s", (in_date,))
     att= cursor.fetchall()

     if not att:
         print("No attendance found.\n")
         attendance()
         return

     print("Atendance List:")
     print("Attendance ID     Event_ID     User Name  Seat Number    Time    Date  Status  ")
     print("-" * 100)
     for emp in att:
         print(f" {emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]} \n{emp[6]}\n")
     print()
     attendance()
         
def attendance_emp():
     

     emp = input("Enter the Event ID attendance list  you want to search: ")

     cursor.execute("SELECT * FROM attendance WHERE event_id=%s", (emp,))
     att= cursor.fetchall()

     if not att:
         print("NO Attendance found.\n")
         attendance()
         return

     print("Atendance List:")
     print("Attendance ID     Event_ID     User Name  Seat Number    Time    Date  Status  ")
     print("-" * 100)
     for emp in att:
         print(f" {emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]} \n{emp[6]}\n")
     print()
     
     attendance()
     
def attendance_all():
     

     cursor.execute("SELECT * FROM attendance")
     att= cursor.fetchall()

     if not att:
         print("No Attendance  found.\n")
         attendance()
         return

     print("Atendance List:")
     print("Attendance ID     Event_ID     User Name  Seat Number    Time    Date  Status  ")
     print("-" * 100)
     for emp in att:
         print(f" {emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]} \n{emp[6]}\n")
     print()

     
     attendance()  



def Protocols():
    print("\nHEVENT MANAGEMENT SYSTEM(Protocols)")
    print("1. View Protocols for Event") 
    print("2. Add Protocols  ")
    print("3. Update Protocols  ")
    print("4. View All Protocols ")
    print("5. Delete Protocols ")
    print("6. Back to Menu(others)")
    print("7. Back to Main Admin Menu")
    print("8. Exit.....")

    choice = input("Enter your choice: ")
    if choice == "1":
        protocols_event()
        
    elif choice == "2":
        add_protocols()
        
    elif choice == "3":
        protocols_update()
        
        
    elif choice == "4":
        protocols_all()
        
    elif choice == "5":
        protocols_delete()
      
    elif choice == "6":
        main()
        
    elif choice == "7":
        import admin
        
    elif choice == "8":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        Protocols()



def protocols_delete():
    print('delete protocols')
    
    id = input("Enter the Protocols ID to delete it : ")

    cursor.execute("DELETE FROM protocol WHERE protocol_id=%s", (id,))
    
    db.commit()
   
    print("Protocols deleted successfully!\n")
    Protocols()
    return

         
def protocols_event():
     

     emp = input("Enter the Event ID for which you want to view the protocols: ")

     cursor.execute("SELECT * FROM protocol WHERE event_id=%s", (emp,))
     pay= cursor.fetchone()

     if not pay:
         print("NO Protocols found for this event ID.\n")
         Protocols()
         return
     print('=' * 50) 
     print("\nProtocols for Event ID  :", emp)
     print(f"Dress Code              : {pay[2]}")     
     print(f"Chair Person            : {pay[3]}")
     print(f"Venue Setup             : {pay[4]}")
     print(f"Other Protocols         : {pay[5]}")
     print(f"Entering Requirement    : {pay[6]}\n\n")
     print('=' * 50) 
     print()
     
     Protocols()
     
     
def add_protocols():
    emp = input("Enter the Event ID for which you want to add the protocols: ")

    dress_code = input("Enter Dress Code: ")
    chair_person = input("Enter Chair Person: ")
    venue_setup = input("Enter Venue Setup: ")
    other_protocols = input("Enter Other Protocols: ")
    entering_requirement = input("Enter Entering Requirement: ")

    cursor.execute("INSERT INTO protocol (event_id, dress_code, chair_person, venue_setup, other_protocols, entering_requirements) VALUES (%s, %s, %s, %s, %s, %s)", (emp, dress_code, chair_person, venue_setup, other_protocols, entering_requirement))
    db.commit()

    print("Protocols added successfully.")
    
    Protocols()
    
    
def protocols_update():
   
    print('update protocols')
    
    id = input("Enter the Protocols ID to Update it: ")

    cursor.execute("SELECT * FROM protocol WHERE protocol_id=%s", (id,))
    prot = cursor.fetchone()

    if not prot:
        print("Event not found.\n")
        Protocols()
        return

    print("Current Protocols:")

    dress_code = input(f"Enter the new Dress Code or ({prot[2]}): ") or prot[2]
    chair_person = input(f"Enter the new Chair Person or ({prot[3]}) : ") or prot[3]
    venue_setup = input(f"Enter the new Venue Setup or ({prot[4]}): ") or prot[4]
    other_protocols = input(f"Enter Other Protocols or ({prot[5]}): ") or prot[5]
    entering_requirement = input(f"Enter Entering Requirement or ({prot[6]}): ") or prot[6]
    
    query = "UPDATE protocol SET dress_code=%s, chair_person=%s, venue_setup=%s, other_protocols=%s, entering_requirements=%s WHERE protocol_id=%s"
    values = (dress_code, chair_person, venue_setup, other_protocols,entering_requirement, id)
  
    
    cursor.execute(query, values)
    db.commit()
   
    print("Event updated successfully!\n")
    Protocols()
    

def protocols_all(): 
    print("\nProtocols List:")
   
    print("-" * 100)
    cursor.execute("SELECT * FROM protocol")
    prot = cursor.fetchall()
    
    for pay in prot:
     print("-" * 100) 
     print(f"\nProtocols for Event ID  :", pay[1])
     print(f"Dress Code              : {pay[2]}")     
     print(f"Chair Person            : {pay[3]}")
     print(f"Venue Setup             : {pay[4]}")
     print(f"Other Protocols         : {pay[5]}")
     print(f"Entering Requirement    : {pay[6]}\n\n")
     print("-" * 100)

    
    Protocols()   
    
    
    
    
    
    
    
    

def special_guests():
    print("\nHEVENT MANAGEMENT SYSTEM(Special Guests)")
    print("1. View Special Guests for Event") 
    print("2. Add Special Guests  ")
    print("3. Update Special Guests  ")
    print("4. Delete Special Guests ")
    print("5. Back to Menu(others)")
    print("6. Back to Main Admin Menu")
    print("7. Exit.....")

    choice = input("Enter your choice: ")
    if choice == "1":
        special_guests_event()
        
    elif choice == "2":
        add_special_guests()
        
    elif choice == "3":
        special_guests_update()
        
        
    elif choice == "4":
        special_guests_delete()
        
        
    elif choice == "5":
        main()
        
    elif choice == "6":
        import admin
        
    elif choice == "7":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        special_guests()
        
        
def special_guests_event():
     

     emp = input("Enter the Event ID for which you want to view the special guests: ")

     cursor.execute("SELECT * FROM special_guests WHERE event_id=%s", (emp,))
     pay= cursor.fetchall()

     if not pay:
         print("NO Special Guests found for this event ID.\n")
         special_guests()
         return
     print("\nSpecial Guests for Event ID:", emp)
     for ep in pay:
       
        print(f"\nName                : {ep[2]}")     
        print(f"Titles or Positions : {ep[3]}")
        print("-" * 50)
        print()
     
     special_guests()
     
def add_special_guests():
    emp = input("Enter the Event ID for which you want to add the special guests: ")

    name = input("Enter Name: ")
    titles_or_positions = input("Enter Titles or Positions: ")

    cursor.execute("INSERT INTO special_guests (event_id, guest_name, guest_title_position) VALUES (%s, %s, %s)", (emp, name, titles_or_positions))
    db.commit()

    print("Special Guests added successfully.")
    
    special_guests()
    
    
def special_guests_update():
    print('update special guests')
    
    id = input("Enter the Guest ID to Update : ")

    cursor.execute("SELECT * FROM special_guests WHERE guests_id=%s", (id,))
    prot = cursor.fetchone()

    if not prot:
        print("Event not found.\n")
        special_guests()
        return

    print("Current Special Guests:")

    name = input(f"Enter the new Name or ({prot[2]}): ") or prot[2]
    titles_or_positions = input(f"Enter the new Titles or Positions or ({prot[3]}) : ") or prot[3]
    
    query = "UPDATE special_guests SET guest_name=%s, guest_title_position=%s WHERE guests_id=%s"
    values = (name, titles_or_positions, id)
  
    
    cursor.execute(query, values)
    db.commit()
   
    print("Event updated successfully!\n")
    special_guests()


def special_guests_delete():
    print('delete special guests')
    
    id = input("Enter the Guest ID to delete it Special Guests: ")

    cursor.execute("DELETE FROM special_guests WHERE guests_id=%s", (id,))
    
    db.commit()
   
    print("Special Guests deleted successfully!\n")
    special_guests()
    return


def Bookings():
    print("\nHEVENT MANAGEMENT SYSTEM(Bokings)")
    print("1. View Bokings for Event") 
    print("2. View Bokings Details for Event")
    print("3. Update Bokings Details  ")
    print("4. Add Bokings Details  ")
    print("5. View All Bokings ")
    print("6. View All Bokings Details ")
    print("7. Delete Bokings Details ")
    print("8. Back to Menu(others)")
    print("9. Back to Main Admin Menu")
    print("0. Exit.....")

    choice = input("Enter your choice: ")
    if choice == "1":
        bookings_event()
        
    elif choice == "2":
        view_bookings_details()
        
    elif choice == "3":
        bookings_update_details()
        
        
    elif choice == "4":
        add_bookings_details()
        
    elif choice == "5":
        bokings_view_all()
        
    elif choice == "6":
        bookings_view_all_details()
    
        
    elif choice == "7":
        bookings_delete_details()
        
      
    elif choice == "8":
        main()
        
    elif choice == "9":
        import admin
        
    elif choice == "0":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        Bookings()


def bookings_event():
     

     emp = input("Enter the Event ID for which you want to view the Bokings: ")

     cursor.execute("SELECT * FROM booking WHERE event_id=%s", (emp,))
     pay= cursor.fetchone()

     if not pay:
         print("NO Bookings found for this event ID.\n")
         Bookings()
         return

     print("\nBokings for Event ID:", emp)
     print(f"Booking ID : {pay[0]}")     
     print(f"Event ID : {pay[1]}")
     print(f"User Name : {pay[2]}")
     print(f"Seat Number : {pay[3]}")

     
     Bookings()
     
def add_bookings_details():
    emp = input("Enter the Event ID for which you want to add the Bookings details: ")
    seat_number = input("Enter Number Seats: ")

    cursor.execute("INSERT INTO booking_details (event_id, number_seats) VALUES (%s, %s, %s)", (emp, seat_number))
    db.commit()

    print("Bookings added successfully.")
    
    Bookings()




def bookings_update_details():
    print('update bookings')
    
    id = input("Enter the Event ID to Update it Bookings details: ")

    cursor.execute("SELECT * FROM booking_details WHERE event_id=%s", (id,))
    prot = cursor.fetchone()

    if not prot:
        print("Event not found.\n")
        Bookings()
        return

    print("Current Bookings:")

    seat_number = input(f"Enter the new Seat Number or ({prot[3]}): ") or prot[3]
    
    query = "UPDATE booking SET number_seats=%s WHERE booking_id=%s"
    values = (seat_number, id)
  
    
    cursor.execute(query, values)
    db.commit()
   
    print("Event updated successfully!\n")
    Bookings()
    
  
def bokings_view_all():
    print("\nBokings List:")
    print("ID\tEvent ID\tUser Name\tSeat Number")
    print("-" * 100)
    cursor.execute("SELECT * FROM booking")
    prot = cursor.fetchall()
    if not prot:
        print("No Bookings found.\n")
        Bookings()
        return
    
    for emp in prot:
        print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}")
    
    Bookings()
    return
 
 
 
def bookings_view_all_details():
    print("\nBookings Details List:")
    print("ID\tEvent ID\tNumber of Seats")
    print("-" * 100)
    cursor.execute("SELECT * FROM booking_details")
    prot = cursor.fetchall()
    
    if not prot:
        print("No Bookings found.\n")
        Bookings()
        return
    
    for emp in prot:
        print(f"{emp[0]}\t{emp[1]}\t{emp[2]}")
    
    Bookings()
    return 
    
def bookings_delete_details():
    print('delete bookings')
    
    id = input("Enter the Event ID to delete it Bookings details: ")

    cursor.execute("DELETE FROM booking_details WHERE event_id=%s", (id,))
    
    db.commit()
   
    print("Bookings details deleted successfully!\n")
    Bookings()
    return
    
def view_bookings_details():
    print('View Event Bookings details')
    
    id = input("Enter the Event ID to view it Bookings details: ")

    cursor.execute("SELECT * FROM booking_details WHERE event_id=%s", (id,))
    pay = cursor.fetchone()

   

    if not pay:
         print("NO Bookings found for this event ID.\n")
         Bookings()
         return

    print("\nEvent Bookings details  for Event ID:", id)
    print(f"Details  ID : {pay[0]}")      
    print(f"Number of seats : {pay[2]}")

  
    Bookings()

    
    
    
    
    
    
    
    
    
def Ticket_list():
    print("\nEVENT MANAGEMENT SYSTEM(Ticket list)")
    print("1. View Ticket Sales list for Event") 
    print("2. Add Ticket details  ")
    print("3. Update Ticket details  ")
    print("4. Delete Ticket details ")
    print("5. View Ticket Details for Event")
    print("6. View All Ticket Sales list ")
    print("7. View All Ticket Details")
    print("8. Back to Menu(others)")
    print("9. Back to Main Admin Menu")
    print("0. Exit.....")

    choice = input("Enter your choice: ")
    if choice == "1":
        ticket_list_event()
        
    elif choice == "2":
        add_ticket_details()
        
    elif choice == "3":
        ticket_details_update()
        
        
    elif choice == "4":
        ticket_details_delete()
        
        
    elif choice == "5":
        ticket_details_view_event()
        
    elif choice == "6":
        ticket_all_sales()
    
        
    elif choice == "7":
        ticket_all_details()
        
      
    elif choice == "8":
        main()
        
    elif choice == "9":
        import admin
        
    elif choice == "0":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        Ticket_list()

  
  
def ticket_list_event():
     

     emp = input("Enter the Event ID for which you want to view the Ticket list: ")

     cursor.execute("SELECT * FROM ticket_sales WHERE event_id=%s", (emp,))
     ama= cursor.fetchall()

     if not ama:
         print("NO Ticket list found for this event ID.\n")
         Ticket_list()
         return

     print("\nTicket list for Event ID:", emp)
     for pay in ama:
        print(f"Ticket ID    : {pay[0]}")     
        print(f"User Name    : {pay[3]}")
        print(f"Ticket Type  : {pay[2]}")
        print(f"Seat Number  : {pay[4]}")
        print(f"Price        : {pay[5]}\n\n")

     
     Ticket_list()
  
  
  
def add_ticket_details():
    emp = int(input("Enter the Event ID for which you want to add the Ticket details: "))
    num_ticket_vip =int(input("Enter Number of VIP Tickets : "))
    price_ticket_vip =int(input("Enter Number of VIP Tickets : "))
    num_ticket_regular = int(input("Enter Number of Regular Tickets : "))
    price_ticket_regular = int(input("Enter Number of Regular Tickets : "))
    
    sql = "INSERT INTO ticket_details (event_id, number_ticket_VIP, number_ticket_regular, VIP_price, regular_price) VALUES (%s, %s, %s, %s, %s)"
    val = (emp, num_ticket_vip, num_ticket_regular, price_ticket_vip, price_ticket_regular)
    cursor.execute(sql, val)
    db.commit()

    print("Ticket details added successfully.")
    
    Ticket_list()
   

def ticket_details_update():
    print('update ticket details')
    
    id = input("Enter the Details ID to Update it Ticket details: ")

    cursor.execute("SELECT * FROM ticket_details WHERE details_id=%s", (id,))
    prot = cursor.fetchone()

    if not prot:
        print("Event not found.\n")
        Ticket_list()
        return

    print("Current Ticket details:")
    
    
    event_id= int(input(f"Enter the new Event ID or ({prot[1]}): "))or prot[1]
    num_ticket_vip = int(input(f"Enter the new Number of VIP Tickets or ({prot[2]}): ")) or prot[2]
    price_ticket_vip = int(input(f"Enter the new Price of VIP Tickets or ({prot[3]}) : ")) or prot[3]
    num_ticket_regular = int(input(f"Enter the new Number of Regular Tickets or ({prot[4]}): ")) or prot[4]
    price_ticket_regular = int(input(f"Enter the new Price of Regular Tickets or ({prot[5]}): ")) or prot[5]
    
    query = "UPDATE ticket_details SET event_id=%s, number_ticket_VIP=%s, number_ticket_regular=%s, VIP_price=%s, regular_price=%s WHERE details_id=%s"
    values = (event_id, num_ticket_vip, num_ticket_regular, price_ticket_vip, price_ticket_regular, id)
  
    
    cursor.execute(query, values)
    db.commit()
   
    print("Event updated successfully!\n")
    Ticket_list()
   
   
def ticket_details_delete():
    print('delete ticket details')
    
    id = input("Enter the Details ID to delete it Ticket details: ")

    cursor.execute("DELETE FROM ticket_details WHERE details_id=%s", (id,))
    
    db.commit()
   
    print("Ticket details deleted successfully!\n")
    Ticket_list()
    return


def ticket_details_view_event():
    print('View Event Ticket details')
    
    id = input("Enter the Event ID to view it Ticket details: ")

    cursor.execute("SELECT * FROM ticket_details WHERE event_id=%s", (id,))
    pay = cursor.fetchone()

   

    if not pay:
         print("NO Ticket details found for this event ID.\n")
         Ticket_list()
         return

    print("\nEvent Ticket details  for Event ID:", id)
    print(f"Details  ID : {pay[0]}")      
    print(f"Number of VIP Tickets : {pay[1]}")
    print(f"Number of Regular Tickets : {pay[2]}")
    print(f"Price of VIP Tickets : {pay[3]}")
    print(f"Price of Regular Tickets : {pay[4]}")

  
    Ticket_list()
    return
   
def ticket_all_sales():
    print("\nTicket Sales List:")
    print("ID\tEvent ID\tUser Name\tTicket Type\tSeat Number\tPrice")
    print("-" * 100)
    cursor.execute("SELECT * FROM ticket_sales")
    prot = cursor.fetchall()
    
    if not prot:
        print("No Ticket Sales found.\n")
        Ticket_list()
        return
    
    for emp in prot:
        print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]}")
    
    Ticket_list()
    return   

def ticket_all_details():
    print("\nTicket Details List:")
    print("ID\tEvent ID\tNumber of VIP Tickets\tNumber of Regular Tickets\tPrice of VIP Tickets\tPrice of Regular Tickets")
    print("-" * 100)
    cursor.execute("SELECT * FROM ticket_details")
    prot = cursor.fetchall()
    
    if not prot:
        print("No Ticket details found.\n")
        Ticket_list()
        return
    
    for emp in prot:
        print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}\t{emp[4]}\t{emp[5]}")
    
    Ticket_list()
    return


        
def reports():
    print("\nEVENT MANAGEMENT SYSTEM(Reports)")
    print("1. View Reports for Live Events") 
    print("2. view Reports for Previous Events")
    print("3. view Reports for Upcoming Events")
    print("4. Back to Menu(others)")
    print("5. Back to Main Admin Menu")
    print("6. Exit.....")

    choice = input("Enter your choice: ")
    if choice == "1":
        reports_live()
        
    elif choice == "2":
        reports_past()
        
    elif choice == "3":
        reports_upcoming()
        
        
        
    elif choice == "4":
        main()
        
    elif choice == "5":
        import admin
        
    elif choice == "6":
        print("Exiting system. Goodbye!")
    
    else:
        print("Invalid choice! Please Try Again.\n")
        reports()

def reports_live():
    
    emp = input("Enter the Event ID for which you want to view the reports: ")

    cursor.execute("SELECT * FROM event1 WHERE ID=%s AND status='Live'", (emp,))
    pay= cursor.fetchone()
    
    
    if not pay:
         print("NO Reports found for this event ID.\n")
         reports()
         return

    print("\nReports for Event ID   :", emp)
    print(f"Event Name              : {pay[2]}")     
    print(f"Event Date              : {pay[5]}")
    print(f"Event Starting Time     : {pay[2]}")
    print(f"Event Ending Time       : {pay[6]}")
    print(f"Event Venue             : {pay[3]}")
    print(f"Event ticket sales      : {pay[7]}")
    print(f"Event Status            : {pay[8]}")
    if pay[7] == 'Yes':
        cursor.execute("SELECT * FROM ticket_details WHERE event_id=%s", (emp,))
        pay2= cursor.fetchone()

        cursor.execute("SELECT COUNT(*) FROM ticket_sales  WHERE event_id=%s AND ticket_type='VIP' ", (emp,))
        pay3= cursor.fetchone()
        print(f"The Number of VIP Tickets is : {pay2[2]}")
        print(f"The Number of Regular Tickets is : {pay2[3]}")
        print(f"The Number of VIP Tickets sold is : {pay3[0]}")
        cursor.execute("SELECT COUNT(*) FROM ticket_sales  WHERE event_id=%s AND ticket_type='Regular' ", (emp,))
        pay4= cursor.fetchone()
        print(f"The Price of VIP Tickets : {pay2[4]}")
        print(f"The Price of Regular Tickets : {pay2[5]}")
        print(f"The Number of Regular Tickets Sold : {pay4[0]}")
        
        sum_vip = pay3[0] * pay2[4]
        sum_regular = pay4[0] * pay2[5]
        print(f"The Total Number of Tickets Sold  is : {pay3[0] + pay4[0]}")
        print(f"The Total Revenue from VIP Tickets is : {sum_vip}")
        print(f"The Total Revenue from Regular Tickets is : {sum_regular}")
        print(f"The Total Revenue from all Tickets is : {sum_vip + sum_regular}")
        boi= pay3[0] + pay4[0]    
        
    else:
        cursor.execute("SELECT * FROM booking_details WHERE event_id=%s", (emp,))
        pay5= cursor.fetchone()
        print(f"The Number of Seats is : {pay5[2]}")
        cursor.execute("SELECT COUNT(*) FROM booking  WHERE event_id=%s ", (emp,))
        pay6= cursor.fetchone()
        print(f"The Number of Seats booked is : {pay6[0]}")
        print(f"The Number of Seats Remaining is : {pay5[2] - pay6[0]}")
        boi1= pay6[0]
    
    cursor.execute("SELECT count(*) FROM attendance WHERE event_id=%s and check_in_or_out='check_in' ", (emp,))
    pay7= cursor.fetchone()
    print(f"Number of user that has checked in currently is : {pay7[0]}")
   
    reports()



def reports_upcoming():
    
    emp = input("Enter the Event ID for which you want to view the reports: ")

    cursor.execute("SELECT * FROM event1 WHERE ID=%s AND status='Upcoming'", (emp,))
    pay= cursor.fetchone()
   
    
    if not pay:
         print("NO Reports found for this event ID.\n")
         reports()
         return

    print("\nReports for Event ID:", emp)
    print(f"Event Name : {pay[2]}")     
    print(f"Event Date : {pay[5]}")
    print(f"Event Starting Time : {pay[2]}")
    print(f"Event Ending Time : {pay[6]}")
    print(f"Event Venue : {pay[3]}")
    print(f"Event ticket sales : {pay[7]}")
    print(f"Event Status : {pay[8]}")
    
    
    if pay[7] == 'Yes':
        cursor.execute("SELECT * FROM ticket_details WHERE event_id=%s", (emp,))
        pay2= cursor.fetchone()

        cursor.execute("SELECT COUNT(*) FROM ticket_sales  WHERE event_id=%s AND ticket_type='VIP' ", (emp,))
        pay3= cursor.fetchone()
        print(f"The Number of VIP Tickets is : {pay2[2]}")
        print(f"The Number of Regular Tickets is : {pay2[3]}")
        print(f"The Number of VIP Tickets Sold is : {pay3[0]}")
        cursor.execute("SELECT COUNT(*) FROM ticket_sales  WHERE event_id=%s AND ticket_type='Regular' ", (emp,))
        pay4= cursor.fetchone()
        print(f"The Number of Regular Tickets Sold is : {pay4[0]}")
        print(f"The Price of VIP Tickets is : {pay2[4]}")
        print(f"The Price of Regular Tickets is : {pay2[5]}")
      
        
        sum_vip = pay3[0] * pay2[4]
        sum_regular = pay4[0] * pay2[5]
        print(f" Total Number of Tickets Sold is : {pay3[0] + pay4[0]}")
        print(f" Total Revenue from VIP Tickets  is : {sum_vip}")
        print(f" Total Revenue from Regular Tickets is : {sum_regular}")
        print(f" Total Revenue from all Tickets is : {sum_vip + sum_regular}")
        boi= pay3[0] + pay4[0]    
        
    else:
        cursor.execute("SELECT * FROM booking_details WHERE event_id=%s", (emp,))
        pay5= cursor.fetchone()
        print(f"The Number of Seats is : {pay5[2]}")
        cursor.execute("SELECT COUNT(*) FROM booking  WHERE event_id=%s ", (emp,))
        pay6= cursor.fetchone()
        print(f"The Number of Seats booked is : {pay6[0]}")
        print(f"The Number of Seats available is : {pay5[2] - pay6[0]}")
  
        boi1= pay6[0]
    
    
    reports()


def reports_past():
    
    emp = input("Enter the Event ID for which you want to view the reports: ")

    cursor.execute("SELECT * FROM event1 WHERE ID=%s AND status='Past'", (emp,))
    pay= cursor.fetchone()
    
    
    
    if not pay:
         print("NO Reports found for this event ID.\n")
         reports()
         return

    print("\nReports for Event ID:", emp)
    print(f"Event Name : {pay2[2]}")     
    print(f"Event Date : {pay[5]}")
    print(f"Event Starting Time : {pay[2]}")
    print(f"Event Ending Time : {pay[6]}")
    print(f"Event Venue : {pay[3]}")
    print(f"Event ticket sales : {pay[7]}")
    print(f"Event Status : {pay[8]}")
    
    
    if pay[7] == 'Yes':
        cursor.execute("SELECT * FROM ticket_details WHERE event_id=%s", (emp,))
        pay2= cursor.fetchone()

        cursor.execute("SELECT COUNT(*) FROM ticket_sales  WHERE event_id=%s AND ticket_type='VIP' ", (emp,))
        pay3= cursor.fetchone()
        print(f"The  Number of VIP Tickets is : {pay2[2]}")
        print(f"The Number of Regular Tickets is : {pay2[3]}")
        cursor.execute("SELECT COUNT(*) FROM ticket_sales  WHERE event_id=%s AND ticket_type='Regular' ", (emp,))
        pay4= cursor.fetchone()
        print(f"The Price of VIP Tickets was : {pay2[4]}")
        print(f"The Price of Regular Tickets was : {pay2[5]}")
      
        
        sum_vip = pay3[0] * pay2[4]
        sum_regular = pay4[0] * pay2[5]
        print(f"The Total Number of Tickets Sold is : {pay3[0] + pay4[0]}")
        print(f"The Total Number of VIP Tickets Sold was : {pay3[0]}")
        print(f"The Total Number of Regular Tickets Sold was : {pay4[0]}")
        print(f"The Total Revenue from VIP Tickets was : {sum_vip}")
        print(f"The Total Revenue from Regular Tickets was : {sum_regular}")
        print(f"The Total Revenue from all Tickets  was : {sum_vip + sum_regular}")
        boi= pay3[0] + pay4[0]    
        
    else:
        cursor.execute("SELECT * FROM booking_details WHERE event_id=%s", (emp,))
        pay5= cursor.fetchone()
        print(f"Event Number of Seats : {pay5[2]}")
        cursor.execute("SELECT COUNT(*) FROM booking  WHERE event_id=%s ", (emp,))
        pay6= cursor.fetchone()
        print(f"Event Number of Seats booked : {pay6[0]}")
        print(f"Event Number of Seats Remaining : {pay5[2] - pay6[0]}")
        boi1= pay6[0]
    
    cursor.execute("SELECT count(*) FROM attendance WHERE event_id=%s and check_in_or_out='check_in' ", (emp,))
    pay7= cursor.fetchone()
    print(f"Number of user that has checked in : {pay7[0]}")
   
    
    reports()
    
    
    
    
def main():
    print('EVENT MANAGEMENT SYSTEM(others)')
    print('1) Attendance list\n2) Protocols\n3) Special Guests\n4) Bookings\n5) Ticket list\n6) Reports\n7)Back to main menu\n8) Exit........\n')

    choice1=int(input ('Enter your Option: '))
    if choice1==1:
        attendance()
        
    elif choice1==2:
        Protocols()
        
    elif choice1==3:
        special_guests()
        
    elif choice1==4:
        Bookings()
    
    elif choice1==5:
        Ticket_list()
        
    elif choice1==6:
        reports()
        
    elif choice1==8:
        print("Exiting system. Goodbye!")    
        
    elif choice1==7:
        import admin
        
    else:
        print('Enter valid option (1-6)')
        main()


main()