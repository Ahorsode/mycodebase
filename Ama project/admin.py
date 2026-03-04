import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="EMS"
)

cursor = db.cursor()



def main():
    print('\n\nEVENT MANAGEMENT SYSTEM')
    print('1) Add event\n2) View events\n3) Delete events\n4) Update events\n5) Reports \n6) Others \n7) exiting.....')
    choice1=int(input ('Enter your Option: '))
    if choice1==1:
        add_event()
        
    elif choice1==2:
        view_event()
        
    elif choice1==3:
        delete_event()
        
    elif choice1==4:
        update_event()
    
    elif choice1==5:
        reports()
    
    elif choice1==6:
        import others
        others.main()
        
    elif choice1==7:
        exit()
        
    else:
        print('Enter valid option (1-6)')
        main()



def add_event():
    
    
    print('\n\nAdd new event')
    id  =int(input('Enter event id       : '))
    name    =input('Enter event name     : ')
    time    =input('Enter time           : ')
    venue   =input('Enter venue          :')
    details =input('Enter event details  : ')
    DATE =   input('Enter event date     : ')
    clos_time=input('Enter event closing time: ')
    sale=input('Tickes sales? (Y/N): ')

    if sale.upper() == 'N':
        number = input('Enter number of seats: ') 
        sql = "INSERT INTO booking_details (event_id,number_seats) VALUES (%s, %s)"
        val = (id, number)
        cursor.execute(sql, val)    
        db.commit()
    else:
        
        print('enter the details of ticket sales')
        price1= input('Enter ticket price for regular (GHS) : ')
        quantity1 = input('Enter ticket quantity for regular : ')
        price = input('Enter ticket price for VIP  (GHS): ')
        quantity = input('Enter ticket quantity for VIP : ')
        sql = "INSERT INTO ticket_details (event_id,number_ticket_VIP, number_ticket_regular,VIP_price, regular_price) VALUES (%s, %s, %s, %s, %s)"
        val = (id, quantity, quantity1, price, price1)
        cursor.execute(sql, val)    
        db.commit()
    
    stu='Upcoming'
    
    
    sql = "INSERT INTO event1 (ID, NAME, STARTING_TIME, venue, DETAILS,date,closing_time,ticket_sales,status) VALUES (%s, %s, %s, %s, %s, %s, %s , %s, %s)"
    val = (id, name, time, venue, details,DATE, clos_time, sale, stu)

    cursor.execute(sql, val)    
    db.commit()
    
    add=input('Do you want to add the Portocol for the event? (y/n): ')
    if add.lower() == 'y':
        dress_code = input("Enter Dress Code: ")
        chair_person = input("Enter Chair Person: ")
        venue_setup = input("Enter Venue Setup: ")
        other_protocols = input("Enter Other Protocols: ")
        entering_requirement = input("Enter Entering Requirement: ")

        cursor.execute("INSERT INTO protocol (event_id, dress_code, chair_person, venue_setup, other_protocols, entering_requirements) VALUES (%s, %s, %s, %s, %s, %s)", (id, dress_code, chair_person, venue_setup, other_protocols, entering_requirement))
        db.commit()
        print("Protocols added successfully.")
        
    else:
        print("No protocols added.")
    
    add2 = input("Do you want to add  spcial guests? (y/n): ")
    if add2.lower() == 'y':
        name = input("Enter Name: ")
        titles_or_positions = input("Enter Titles or Positions: ")

        cursor.execute("INSERT INTO special_guests (event_id, guest_name, guest_title_position) VALUES (%s, %s, %s)", (id, name, titles_or_positions))
        db.commit()

        print("Special Guests added successfully.")
        
    else:
        print("No special guests added.")

    
    main()
    

def view_event():
    print('View Events')

    
    cursor.execute("SELECT * FROM event1")
    event1 = cursor.fetchall()

   
    if not event1:
        print("No events found.\n")
    

    print("\nEvent List:")
    
    for e in event1:
        print(*"*"*17)
        print(f"ID              : {e[0]}")
        print(f"Name            : {e[1]}")
        print(f"Starting Time   : {e[2]}")
        print(f"Venue           : {e[3]}")
        print(f"Details         : {e[4]}")
        print(f"Date            : {e[5]}")
        print(f"Closing Time    : {e[6]}")
        print(f"Ticket Sales    : {e[7]}")
        print(*"="*50)
    print()
   

    main()
    
    
def delete_event():
    print('delete events')
    
   

    id = input("Enter Event ID to delete: ")

    cursor.execute("DELETE FROM event1 WHERE ID=%s", (id,))
    
    db.commit()
   
    main()

    print("Event deleted successfully!\n")
    
def update_event():
    print('update events')
    
    id = input("Enter vent ID to update: ")

    cursor.execute("SELECT * FROM event1 WHERE ID=%s", (id,))
    event1 = cursor.fetchone()

    if not event1:
        print("Event not found.\n")
        return

    name = input(f"Enter new Name ({event1[1]}): ") or event1[1]
    TIME = input(f"Enter new Time ({event1[2]}): ") or event1[2]
    venue = input(f"Enter new venue ({event1[3]}): ") or event1[3]
    Details = input(f"Enter new Details ({event1[4]}): ") or event1[4]

    query = "UPDATE event1 SET NAME=%s, TIME=%s, venue=%s, DETAILS=%s WHERE ID=%s"
    values = (name, TIME, venue, Details, id)
    
    cursor.execute(query, values)
   
    print("Event updated successfully!\n")
    main()
 



        
def reports():
    print("\nEVENT MANAGEMENT SYSTEM(Reports)")
    print("1. View Reports for Events") 
    print("2. Back to Main Menu")
    print("3. Back to login menu")
    print("4. Exit.....")

    choice = input("Enter your choice: ")
   
        
    if choice == "1":
        reports_upcoming()
        
        
        
    elif choice == "2":
        main()
        
    elif choice == "3":
        import ems
        
    elif choice == "4":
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

    print("\nReports for Event ID:", emp)
    print(f"Event Name          : {pay[2]}")     
    print(f"Event Date          : {pay[5]}")
    print(f"Event Starting Time : {pay[2]}")
    print(f"Event Ending Time   : {pay[6]}")
    print(f"Event Venue         : {pay[3]}")
    print(f"Event ticket sales  : {pay[7]}")
    print(f"Event Status        : {pay[8]}")
    print(*"="*50)
    if pay[7] == 'Yes':
        cursor.execute("SELECT * FROM ticket_details WHERE event_id=%s", (emp,))
        pay2= cursor.fetchone()

        cursor.execute("SELECT COUNT(*) FROM ticket_sales  WHERE event_id=%s AND ticket_type='VIP' ", (emp,))
        pay3= cursor.fetchone()
        print(f"The Number of VIP Tickets is        : {pay2[2]}")
        print(f"The Number of Regular Tickets is    : {pay2[3]}")
        print(f"The Number of VIP Tickets sold is   : {pay3[0]}")
        cursor.execute("SELECT COUNT(*) FROM ticket_sales  WHERE event_id=%s AND ticket_type='Regular' ", (emp,))
        pay4= cursor.fetchone()
        print(f"The Price of VIP Tickets            : {pay2[4]}")
        print(f"The Price of Regular Tickets        : {pay2[5]}")
        print(f"The Number of Regular Tickets Sold  : {pay4[0]}")
        print(*"="*50)
        sum_vip = pay3[0] * pay2[4]
        sum_regular = pay4[0] * pay2[5]
        print(f"The Total Number of Tickets Sold  is        : {pay3[0] + pay4[0]}")
        print(f"The Total Revenue from VIP Tickets is       : {sum_vip}")
        print(f"The Total Revenue from Regular Tickets is   : {sum_regular}")
        print(f"The Total Revenue from all Tickets is       : {sum_vip + sum_regular}")
        boi= pay3[0] + pay4[0]    
        
    else:
        cursor.execute("SELECT * FROM booking_details WHERE event_id=%s", (emp,))
        pay5= cursor.fetchone()
        print(f"The Number of Seats is              : {pay5[2]}")
        cursor.execute("SELECT COUNT(*) FROM booking  WHERE event_id=%s ", (emp,))
        pay6= cursor.fetchone()
        print(f"The Number of Seats booked is       : {pay6[0]}")
        print(f"The Number of Seats Remaining is    : {pay5[2] - pay6[0]}")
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
    print(*"="*20)
    print("Reports for Event ID    :", emp)
    print(f"Event Name              : {pay[2]}")     
    print(f"Event Date              : {pay[5]}")
    print(f"Event Starting Time     : {pay[2]}")
    print(f"Event Ending Time       : {pay[6]}")
    print(f"Event Venue             : {pay[3]}")
    print(f"Event ticket sales      : {pay[7]}")

    print(*"="*23)
    
    if pay[7] == 'Yes':
        cursor.execute("SELECT * FROM ticket_details WHERE event_id=%s", (emp,))
        pay2= cursor.fetchone()

        cursor.execute("SELECT COUNT(*) FROM ticket_sales  WHERE event_id=%s AND ticket_type='VIP' ", (emp,))
        pay3= cursor.fetchone()
        print(f"The Number of VIP Tickets is            : {pay2[2]}")
        print(f"The Number of Regular Tickets is        : {pay2[3]}")
        print(f"The Number of VIP Tickets Sold is       : {pay3[0]}")
        cursor.execute("SELECT COUNT(*) FROM ticket_sales  WHERE event_id=%s AND ticket_type='Regular' ", (emp,))
        pay4= cursor.fetchone()
        print(f"The Number of Regular Tickets Sold is   : {pay4[0]}")
        print(f"The Price of VIP Tickets is             : {pay2[4]}")
        print(f"The Price of Regular Tickets is         : {pay2[5]}")
        print(*"="*23)
        
        sum_vip = pay3[0] * pay2[4]
        sum_regular = pay4[0] * pay2[5]
        print(f" Total Number of Tickets Sold is        : {pay3[0] + pay4[0]}")
        print(f" Total Revenue from VIP Tickets  is     : {sum_vip}")
        print(f" Total Revenue from Regular Tickets is  : {sum_regular}")
        print(f" Total Revenue from all Tickets is      : {sum_vip + sum_regular}")
        boi= pay3[0] + pay4[0]    
        print(*"="*23)
    else:
       
        cursor.execute("SELECT * FROM booking_details WHERE event_id=%s", (emp,))
        pay5= cursor.fetchone()
        print(f"The Number of Seats is              : {pay5[2]}")
        cursor.execute("SELECT COUNT(*) FROM booking  WHERE event_id=%s ", (emp,))
        pay6= cursor.fetchone()
        print(f"The Number of Seats booked is       : {pay6[0]}")
        print(f"The Number of Seats available is    : {pay5[2] - pay6[0]}")
        print(*"="*23)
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
 






























    
main()