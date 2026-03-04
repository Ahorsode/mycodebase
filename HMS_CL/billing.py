import mysql.connector
import config
import utils

def get_db_connection():
    return mysql.connector.connect(**config.DB_CONFIG)

def admin_billing_menu():
    while True:
        utils.clear_screen()
        menu = ["View Bills", "Create Bill", "Update Bill", "Delete Bill", "Back"]
        choice = utils.display_menu(menu, "Billing Management (Admin)")
        if choice == 5:
            break
        elif choice == 1:
            view_bills()
        elif choice == 2:
            create_bill()
        elif choice == 3:
            update_bill()
        elif choice == 4:
            delete_bill()

def receptionist_billing_menu():
    while True:
        utils.clear_screen()
        menu = ["View Bills", "Create Bill", "Update Bill", "Back"]
        choice = utils.display_menu(menu, "Billing Management (Receptionist)")
        if choice == 4:
            break
        elif choice == 1:
            view_bills()
        elif choice == 2:
            create_bill()
        elif choice == 3:
            update_bill()

def view_bills():
    utils.clear_screen()
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM bills")
    bills = cursor.fetchall()
    cursor.close()
    conn.close()

    print("Bills:")
    for b in bills:
        print(f"Bill ID: {b['bill_id']}, Patient ID: {b['patient_id']}, Appointment ID: {b['appointment_id']}, "
              f"Date: {b['bill_date']}, Amount: {b['total_amount']}, Status: {b['status']}")
    input("Press Enter to continue...")

def create_bill():
    utils.clear_screen()
    print("Create Bill")
    patient_id = input("Patient ID: ")
    appointment_id = input("Appointment ID (optional): ") or None
    bill_date = input("Bill Date (YYYY-MM-DD): ")
    total_amount = input("Total Amount: ")
    payment_method = input("Payment Method (Cash/Card/Insurance/Other): ")

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO bills (patient_id, appointment_id, bill_date, total_amount, payment_method)
        VALUES (%s, %s, %s, %s, %s)
    """, (patient_id, appointment_id, bill_date, total_amount, payment_method))
    bill_id = cursor.lastrowid

    # Add bill items
    while True:
        add_item = input("Add bill item? (y/n): ").lower()
        if add_item != 'y':
            break
        description = input("Item Description: ")
        quantity = input("Quantity: ")
        unit_price = input("Unit Price: ")
        subtotal = float(quantity) * float(unit_price)
        cursor.execute("""
            INSERT INTO bill_items (bill_id, item_description, quantity, unit_price, subtotal)
            VALUES (%s, %s, %s, %s, %s)
        """, (bill_id, description, quantity, unit_price, subtotal))

    conn.commit()
    cursor.close()
    conn.close()
    print("Bill created successfully!")
    input("Press Enter to continue...")

def update_bill():
    utils.clear_screen()
    bill_id = input("Enter Bill ID to update: ")
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM bills WHERE bill_id = %s", (bill_id,))
    bill = cursor.fetchone()
    if not bill:
        print("Bill not found!")
        cursor.close()
        conn.close()
        input("Press Enter to continue...")
        return

    print("Leave blank to keep current value")
    patient_id = input(f"Patient ID ({bill['patient_id']}): ") or bill['patient_id']
    appointment_id = input(f"Appointment ID ({bill['appointment_id']}): ") or bill['appointment_id']
    bill_date = input(f"Bill Date ({bill['bill_date']}): ") or bill['bill_date']
    total_amount = input(f"Total Amount ({bill['total_amount']}): ") or bill['total_amount']
    payment_method = input(f"Payment Method ({bill['payment_method']}): ") or bill['payment_method']
    status = input(f"Status ({bill['status']}): ") or bill['status']

    cursor.execute("""
        UPDATE bills SET patient_id = %s, appointment_id = %s, bill_date = %s, total_amount = %s,
        payment_method = %s, status = %s WHERE bill_id = %s
    """, (patient_id, appointment_id, bill_date, total_amount, payment_method, status, bill_id))
    conn.commit()
    cursor.close()
    conn.close()
    print("Bill updated successfully!")
    input("Press Enter to continue...")

def delete_bill():
    utils.clear_screen()
    bill_id = input("Enter Bill ID to delete: ")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM bill_items WHERE bill_id = %s", (bill_id,))
    cursor.execute("DELETE FROM bills WHERE bill_id = %s", (bill_id,))
    conn.commit()
    cursor.close()
    conn.close()
    print("Bill deleted successfully!" if cursor.rowcount > 0 else "Bill not found!")
    input("Press Enter to continue...")