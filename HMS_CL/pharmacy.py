import mysql.connector
import config
import utils

def get_db_connection():
    return mysql.connector.connect(**config.DB_CONFIG)

def admin_pharmacy_menu():
    while True:
        utils.clear_screen()
        menu = ["View Inventory", "Add Medicine", "Update Medicine", "Delete Medicine", "Back"]
        choice = utils.display_menu(menu, "Pharmacy Inventory (Admin)")
        if choice == 5:
            break
        elif choice == 1:
            view_inventory()
        elif choice == 2:
            add_medicine()
        elif choice == 3:
            update_medicine()
        elif choice == 4:
            delete_medicine()

def view_inventory():
    utils.clear_screen()
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM pharmacy_inventory")
    items = cursor.fetchall()
    cursor.close()
    conn.close()

    print("Pharmacy Inventory:")
    for item in items:
        print(f"ID: {item['item_id']}, Medicine: {item['medicine_name']}, Batch: {item['batch_number']}, "
              f"Quantity: {item['quantity']}, Expiry: {item['expiry_date']}, Price: {item['price']}")
    input("Press Enter to continue...")

def add_medicine():
    utils.clear_screen()
    print("Add Medicine")
    medicine_name = input("Medicine Name: ")
    batch_number = input("Batch Number: ")
    quantity = input("Quantity: ")
    expiry_date = input("Expiry Date (YYYY-MM-DD): ")
    price = input("Price: ")

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO pharmacy_inventory (medicine_name, batch_number, quantity, expiry_date, price)
        VALUES (%s, %s, %s, %s, %s)
    """, (medicine_name, batch_number, quantity, expiry_date, price))
    conn.commit()
    cursor.close()
    conn.close()
    print("Medicine added successfully!")
    input("Press Enter to continue...")

def update_medicine():
    utils.clear_screen()
    item_id = input("Enter Medicine ID to update: ")
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM pharmacy_inventory WHERE item_id = %s", (item_id,))
    item = cursor.fetchone()
    if not item:
        print("Medicine not found!")
        cursor.close()
        conn.close()
        input("Press Enter to continue...")
        return

    print("Leave blank to keep current value")
    medicine_name = input(f"Medicine Name ({item['medicine_name']}): ") or item['medicine_name']
    batch_number = input(f"Batch Number ({item['batch_number']}): ") or item['batch_number']
    quantity = input(f"Quantity ({item['quantity']}): ") or item['quantity']
    expiry_date = input(f"Expiry Date ({item['expiry_date']}): ") or item['expiry_date']
    price = input(f"Price ({item['price']}): ") or item['price']

    cursor.execute("""
        UPDATE pharmacy_inventory SET medicine_name = %s, batch_number = %s, quantity = %s,
        expiry_date = %s, price = %s WHERE item_id = %s
    """, (medicine_name, batch_number, quantity, expiry_date, price, item_id))
    conn.commit()
    cursor.close()
    conn.close()
    print("Medicine updated successfully!")
    input("Press Enter to continue...")

def delete_medicine():
    utils.clear_screen()
    item_id = input("Enter Medicine ID to delete: ")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM pharmacy_inventory WHERE item_id = %s", (item_id,))
    conn.commit()
    cursor.close()
    conn.close()
    print("Medicine deleted successfully!" if cursor.rowcount > 0 else "Medicine not found!")
    input("Press Enter to continue...")