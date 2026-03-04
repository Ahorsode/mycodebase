import mysql.connector
import config
import utils

def get_db_connection():
    return mysql.connector.connect(**config.DB_CONFIG)

def admin_patient_menu():
    while True:
        utils.clear_screen()
        menu = ["Add Patient", "View Patients", "Update Patient", "Delete Patient",
                "View Medical Records", "Add Medical Record", "Back"]
        choice = utils.display_menu(menu, "Patient Management (Admin)")
        if choice == 7:
            break
        elif choice == 1:
            add_patient()
        elif choice == 2:
            view_patients()
        elif choice == 3:
            update_patient()
        elif choice == 4:
            delete_patient()
        elif choice == 5:
            view_medical_records()
        elif choice == 6:
            add_medical_record()

def receptionist_patient_menu():
    while True:
        utils.clear_screen()
        menu = ["Add Patient", "View Patients", "Update Patient", "Back"]
        choice = utils.display_menu(menu, "Patient Management (Receptionist)")
        if choice == 4:
            break
        elif choice == 1:
            add_patient()
        elif choice == 2:
            view_patients()
        elif choice == 3:
            update_patient()

def add_patient():
    utils.clear_screen()
    print("Add New Patient")
    first_name = input("First Name: ")
    last_name = input("Last Name: ")
    dob = input("Date of Birth (YYYY-MM-DD): ")
    gender = input("Gender (Male/Female/Other): ")
    contact = input("Contact Number: ")
    address = input("Address: ")
    emergency_contact = input("Emergency Contact: ")

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO patients (first_name, last_name, date_of_birth, gender, contact_number, address, emergency_contact)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (first_name, last_name, dob, gender, contact, address, emergency_contact))
    conn.commit()
    cursor.close()
    conn.close()
    print("Patient added successfully!")
    input("Press Enter to continue...")

def view_patients():
    utils.clear_screen()
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM patients")
    patients = cursor.fetchall()
    cursor.close()
    conn.close()

    print("Patient List:")
    for p in patients:
        print(f"ID: {p['patient_id']}, Name: {p['first_name']} {p['last_name']}, "
              f"DOB: {p['date_of_birth']}, Gender: {p['gender']}, Contact: {p['contact_number']}")
    input("Press Enter to continue...")

def update_patient():
    utils.clear_screen()
    patient_id = input("Enter Patient ID to update: ")
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM patients WHERE patient_id = %s", (patient_id,))
    patient = cursor.fetchone()
    if not patient:
        print("Patient not found!")
        cursor.close()
        conn.close()
        input("Press Enter to continue...")
        return

    print("Leave blank to keep current value")
    first_name = input(f"First Name ({patient['first_name']}): ") or patient['first_name']
    last_name = input(f"Last Name ({patient['last_name']}): ") or patient['last_name']
    dob = input(f"Date of Birth ({patient['date_of_birth']}): ") or patient['date_of_birth']
    gender = input(f"Gender ({patient['gender']}): ") or patient['gender']
    contact = input(f"Contact Number ({patient['contact_number']}): ") or patient['contact_number']
    address = input(f"Address ({patient['address']}): ") or patient['address']
    emergency_contact = input(f"Emergency Contact ({patient['emergency_contact']}): ") or patient['emergency_contact']

    cursor.execute("""
        UPDATE patients SET first_name = %s, last_name = %s, date_of_birth = %s, gender = %s,
        contact_number = %s, address = %s, emergency_contact = %s
        WHERE patient_id = %s
    """, (first_name, last_name, dob, gender, contact, address, emergency_contact, patient_id))
    conn.commit()
    cursor.close()
    conn.close()
    print("Patient updated successfully!")
    input("Press Enter to continue...")

def delete_patient():
    utils.clear_screen()
    patient_id = input("Enter Patient ID to delete: ")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE patient_id = %s", (patient_id,))
    conn.commit()
    cursor.close()
    conn.close()
    print("Patient deleted successfully!" if cursor.rowcount > 0 else "Patient not found!")
    input("Press Enter to continue...")

def view_medical_records():
    utils.clear_screen()
    patient_id = input("Enter Patient ID to view medical records (leave blank for all): ")
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    if patient_id:
        cursor.execute("SELECT * FROM medical_records WHERE patient_id = %s", (patient_id,))
    else:
        cursor.execute("SELECT * FROM medical_records")
    records = cursor.fetchall()
    cursor.close()
    conn.close()

    print("Medical Records:")
    for r in records:
        print(f"Record ID: {r['record_id']}, Patient ID: {r['patient_id']}, Doctor ID: {r['doctor_id']}, "
              f"Visit Date: {r['visit_date']}, Diagnosis: {r['diagnosis']}")
    input("Press Enter to continue...")

def add_medical_record():
    utils.clear_screen()
    print("Add Medical Record")
    patient_id = input("Patient ID: ")
    doctor_id = input("Doctor ID: ")
    visit_date = input("Visit Date (YYYY-MM-DD): ")
    diagnosis = input("Diagnosis: ")
    treatment = input("Treatment: ")
    prescription = input("Prescription: ")

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO medical_records (patient_id, doctor_id, visit_date, diagnosis, treatment, prescription)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (patient_id, doctor_id, visit_date, diagnosis, treatment, prescription))
    conn.commit()
    cursor.close()
    conn.close()
    print("Medical record added successfully!")
    input("Press Enter to continue...")