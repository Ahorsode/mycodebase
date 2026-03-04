import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="EMS"
)

cursor = db.cursor()



def main():
    print("\n\nWELCOME TO AMA'S EVENT MANAGEMENT SYSTEM")
    print('1) Buy ticket \n2) View events details \n3) Book a Saet\n4) Check-in/CCheck-out\n5) Exit.....')
    choice1=int(input ('Enter your Option: '))
    if choice1==1:
        buy()
        
    elif choice1==2:
        view_event()
        
    elif choice1==3:
        booking()
        
    elif choice1==4:
        checking()
        
    elif choice1==5:
        exit()
        
    else:
        print('Enter valid option (1-5)')
        main()



def buy():
    
    
    cursor.execute("SELECT * FROM event1 WHERE ticket_sales='Yes' ")
    event1 = cursor.fetchall()
   

   
    if not event1:
        print("No events found.\n")
    

    print("\nEvent List:")
   
    for pay in event1:
        print(f"\nEvent ID      : {pay[0]}")     
        print(f"Event Name      : {pay[1]}")
        print(f"Starting Time   : {pay[2]}")
        print(f"Venue           : {pay[3]}")
        print(f"Details         : {pay[4]}")
        print(f"Status          : {pay[8]}")
        print(f"Ticket Sales    : {pay[7]}")
        print(f"Closing Time    : {pay[6]}")
        print(f"Date            : {pay[5]}\n\n")   
        print()
    
    select=int(input ("Enter the event id you want to buy :"))
    cursor.execute("SELECT * FROM ticket_details WHERE event_id=%s", (select,))
    t_details = cursor.fetchone()
    name=input ("\n\nEnter your name :")
    type=input ("select the type of the ticket you want to buy\n1.Ragular\n2.VIP\n enter your option: ")
    if type == '1':
        type = 'Ragular'
        print (f'\n\nYou have selected regular ticket the price is {t_details[5]}')
        price = t_details[5]
        choice = input('select your mode of payment\n1.MOMO\n2.Credit card\nenter your option: ')
        if choice == '1':
            print('you have selected MOMO')
            number = input('Enter your MOMO number: ')
            print('Please check your phone for confirmation')
            print('click enter after you have confirmed your transaction..........')
        elif choice == '2':
            print('you have selected Credit card')
            number = input('Enter your credit card number: ')
            print('Please check your phone for confirmation')
            print('click enter after you have confirmed your transaction..........')
        else:
            print("Invalid option")
        try:
            cursor.execute("SELECT MAX(seat_number) FROM ticket_sales WHERE event_id=%s", (select,))
            number = cursor.fetchone()
            number = number[0] + 1
            print('Your seat number is',number)
        except: 
            number = 1
            print('Your seat number is',number)
    elif type == '2':  
        type = 'VIP'
        print (f'you have selected VIP ticket the price is {t_details[4]}')
        price = t_details[4]
        choice = input('select your mode of payment\n1.MOMO\n2.Credit card\nenter your option: ')
        if choice == '1':
            print('you have selected MOMO')
            number = input('Enter your MOMO number: ')
            print('Please check your phone for confirmation')
            print('click enter after you have confirmed your transaction..........')
        elif choice == '2':
            print('you have selected Credit card')
            number = input('Enter your credit card number: ')
            print('Please check your phone for confirmation')
            print('click enter after you have confirmed your transaction..........')
        else:
            print("Invalid option")
        try:
            cursor.execute("SELECT MAX(seat_number) FROM ticket_sales WHERE event_id=%s", (select,))
            number = cursor.fetchone()
            number = number[0] + 1
            print('seat number is',number)
        except: 
            number = 1
            print('seat number is',number)
    else:
        print("Invalid option")
    
    try:
        sql = "INSERT INTO ticket_sales (event_id, ticket_type,seat_number, user_name, price) VALUES ( %s, %s,%s,%s,%s)"
        val = (select,type,number,name,price)
        cursor.execute(sql, val)  
        db.commit() 
    except mysql.connector.Error as err:
        print(err)
        db.rollback()
    else:
        print("Ticket purchased successfully")
    main()
    

    

def view_event():
    print('\n\nview events')
    sel=int(input('Enter the event id: '))

    
    cursor.execute("SELECT * FROM event1 WHERE ID=%s", (sel,))
    pay = cursor.fetchone()

   
    if not pay:
        print("No events found.\n")
    

    print(f"\nEvent ID      : {pay[0]}")     
    print(f"Event Name      : {pay[1]}")
    print(f"Starting Time   : {pay[2]}")
    print(f"Venue           : {pay[3]}")
    print(f"Details         : {pay[4]}")
    print(f"Status          : {pay[8]}")
    print(f"Ticket Sales    : {pay[7]}")
    print(f"Closing Time    : {pay[6]}")
    print(f"Date            : {pay[5]}\n\n")

    cursor.execute("SELECT * FROM protocol WHERE event_id=%s", (sel,))
    portocols = cursor.fetchone()
    
    if not portocols:  
        print("No portocols found.\n")
    else: 
          
        print(f"Dress code              : {portocols[2]}")
        print(f"Chair Person            : {portocols[3]}")
        print(f"Venue setup             : {portocols[4]}")
        print(f"Other protocols         : {portocols[5]}")
        print(f"Entering Requirements   : {portocols[6]}")
 

    cursor.execute("SELECT * FROM special_guests WHERE event_id=%s", (sel,))
    special_guests = cursor.fetchall()
    
    if not special_guests:
        print("No special guests found.\n")
    
    for s_guest in special_guests:
    
        print(f"Special Guests Name             : {s_guest[2]}")
        print(f"Special Guests Title or Position: {s_guest[3]}")
        
   
   

    main()
    
    
def booking():
    cursor.execute("SELECT * FROM event1 WHERE ticket_sales='No' ")
    event1 = cursor.fetchall()
   

   
    if not event1:
        print("No events found.\n")
    

    print("\nEvent List:")
    
    for pay in event1:
        print(f"\nEvent ID      : {pay[0]}")     
        print(f"Event Name      : {pay[1]}")
        print(f"Starting Time   : {pay[2]}")
        print(f"Venue           : {pay[3]}")
        print(f"Details         : {pay[4]}")
        print(f"Status          : {pay[8]}")
        print(f"Ticket Sales    : {pay[7]}")
        print(f"Closing Time    : {pay[6]}")
        print(f"Date            : {pay[5]}\n\n")
    
    select=int(input ("Enter the event id you want to book a seat :"))
    cursor.execute("SELECT * FROM ticket_details WHERE event_id=%s", (select,))
    t_details = cursor.fetchone()
    name=input ("Enter your name :")
    try:
        cursor.execute("SELECT MAX(seat_number) FROM booking WHERE event_id=%s", (select,))
        number = cursor.fetchone()
        number = number[0] + 1
        print('seat number is',number)
    except: 
        number = 1
        print('seat number is',number)

    
    
   
    sql = "INSERT INTO booking (event_id,seat_number,user_name) VALUES ( %s, %s,%s)"
    val = (select,number,name,)
    cursor.execute(sql, val)  
    db.commit() 
    print('booking successful')


    main()
    
    
    
def checking():
    #print('check in/out')
    
    event_id=int(input ("\nEnter the event id you are checking in/out: "))
    cursor.execute("SELECT ticket_sales FROM event1 WHERE ID=%s", (event_id,))
    
    event1 = cursor.fetchone()
    if not event1:
        print("No events found.\n")
        return
    
    if event1[0] == 'Yes':
        ent='ticket_sales'
        num=3
        num2=4
    
    elif event1[0] == 'No':
        ent='booking'
        num=2
        num2=3
    
    name=input('Enter your name:')

    seat=int(input('Enter your seat number : '))
       
    query = f"SELECT * FROM {ent} WHERE event_id=%s AND seat_number=%s AND user_name=%s"
    cursor.execute(query, (event_id, seat, name,))

    t_details = cursor.fetchone()
    print(event1[0])
    
  
    
    if t_details is None:
            print('Invalid name or seat number')
            print('Please check your name and seat number')
            print('and try again')
            main()
            return
    
 
    else:
        opt = input(' 1.check-in \n 2.check-out\nenter your option: ')
        if opt == '1':
                print('checking in')
                status = 'Check-In'
                sql = "INSERT INTO attendance (event_id,user_name,seat_number, check_in_or_out) VALUES (%s,%s,%s,%s)"
                val = (event_id, name, seat, status)
                
                cursor.execute(sql, val)
                db.commit()
                print('checking in successfully')
                    
        elif opt == '2':
                print('checking out')
                status = 'Check-Out'
                sql = "INSERT INTO attendance (event_id,user_name,seat_number, check_in_or_out) VALUES (%s,%s,%s,%s)"
                val = (event_id, name, seat, status)
                cursor.execute(sql, val)
                db.commit()
                
                print('checking out successfully')
                main()
        
        else:
                print('Invalid option')
                checking()
        
          
            
            
        
    main()
    
#
       
    
   
    
main()