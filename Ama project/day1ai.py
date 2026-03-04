
import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="EMS"
)

cursor = db.cursor()



def main():
    print('EVENT MANAGEMENT SYSTEM')
    print('1) add event\n2) view events\n3) delete events\n4) update events\n5) exit')
    choice1=int(input ('enter your option: '))
    if choice1==1:
        add_event()
        
    elif choice1==2:
        view_event()
        
    elif choice1==3:
        delete_event()
        
    elif choice1==4:
        update_event()
        
    elif choice1==5:
        exit()
        
    else:
        print('enter valid option')
        main()



def add_event():
    
    
    print('add new event')
    id =int(input('enter event id: '))
    name=input('enter event name: ')
    time=input('enter time: ')
    venue=input('enter venue:')
    details = input('enter event details: ')
    
    sql = "INSERT INTO event1 (ID, NAME, TIME, venue, DETAILS ) VALUES (%s, %s, %s, %s, %s)"
    val = (id, name, time, venue, details,)
    cursor.execute(sql, val)
    db.commit()
    
    main()
    

def view_event():
    print('view events')

    
    cursor.execute("SELECT * FROM event1")
    event1 = cursor.fetchall()

   
    if not event1:
        print("No events found.\n")
    

    print("\nEvent List:")
    print("ID\tName\tTime\tVenue\tDetails")
    for e in event1:
        print(f"{e[0]}\t{e[1]}\t{e[2]}\t{e[3]}\t{e[4]}")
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
 

    
main()