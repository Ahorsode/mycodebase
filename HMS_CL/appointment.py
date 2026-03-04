import mysql.connector
import config
import utils

def get_db_connection():
    return mysql.connector.connect(**config.DB_CONFIG)

def admin_appointment_menu():
    while True:
        utils.clear_screen()
        menu = ["View Appointments", "Schedule Appointment", "Cancel Appointment", "Back"]
        choice = utils.display_menu(menu, "Appointment Management (Admin)")
        if choice == 4:
            break
        elif choice == 1:
            view_appointments()
        elif choice == 2:
            schedule_appointment()
        elif choice == 3:
            cancel_appointment()

def receptionist_appointment_menu():
    while True:
        utils.clear_screen()
        menu = ["View Appointments", "Schedule Appointment", "Cancel Appointment", "Back"]
        choice = utils.display_menu(menu, "Appointment Management (Receptionist)")
        if choice == 4:
            break
        elif choice == 1:
            view_appointments()
        elif choice == 2:
            schedule_appointment()
        elif choice == 3:
            cancel_appointment()

def doctor_appointment_menu(doctor_id):
    while True:
        utils.clear_screen()
        menu = ["View My Appointments", "Back"]
        choice = utils.display_menu(menu, "Appointment Management (Doctor)")
        if choice == 2:
            break
        elif choice == 1:
            view_appointments(doctor_id=doctor_id)

def view_appointments(doctor_id=None):
    utils.clear_screen()
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    if doctor_id:
        cursor.execute("SELECT * FROM appointments WHERE doctor_id = %s", (doctor_id,))
    else:
        cursor.execute("SELECT * FROM appointments")
    appointments = cursor.fetchall()
    cursor.close()
    conn.close()

    print("Appointments:")
    for a in appointments:
        print(f"ID: {a['appointment_id']}, Patient ID: {a['patient_id']}, Doctor ID: {a['doctor_id']}, "
              f"Date: {a['appointment_date']}, Status: {a['status']}, Purpose: {a['purpose']}")
    input("Press Enter to continue...")

def schedule_appointment():
    utils.clear_screen()
    print("Schedule Appointment")
    patient_id = input("Patient ID: ")
    doctor_id = input("Doctor ID: ")
    appointment_date = input("Appointment Date (YYYY-MM-DD HH:MM:SS): ")
    purpose = input("Purpose: ")

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO appointments (patient_id, doctor_id, appointment_date, purpose)
        VALUES (%s, %s, %s, %s)
    """, (patient_id, doctor_id, appointment_date, purpose))
    conn.commit()
    cursor.close()
    conn.close()
    print("Appointment scheduled successfully!")
    input("Press Enter to continue...")

def cancel_appointment():
    utils.clear_screen()
    appointment_id = input("Enter Appointment ID to cancel: ")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE appointments SET status = 'Cancelled' WHERE appointment_id = %s", (appointment_id,))
    conn.commit()
    cursor.close()
    conn.close()
    print("Appointment cancelled successfully!" if cursor.rowcount > 0 else "Appointment not found!")
    input("Press Enter to continue...")