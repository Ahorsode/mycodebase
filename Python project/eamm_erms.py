import mysql.connector
import getpass

class RealEstateCLI:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",  # Update with your MySQL user
            password="",  # Update with your MySQL password
            database="real_estate_management"
        )
        self.cursor = self.conn.cursor()
        self.current_user = None
        self.user_role = None

    def login(self):
        print("=== Real Estate Management Login ===")
        username = input("Username: ")
        password = getpass.getpass("Password: ")

        self.cursor.execute("SELECT user_id, username, password_hash, role FROM users WHERE username = %s", (username,))
        user = self.cursor.fetchone()

        if user and password == user[2]:  # Simple password comparison (not secure)
            self.current_user = user[0]
            self.user_role = user[3]
            print(f"Welcome, {username} ({self.user_role})")
            return True
        else:
            print("Invalid credentials")
            return False

    def add_user(self):
        if self.user_role != 'admin':
            print("Access denied: Admin only")
            return

        print("=== Add New User ===")
        username = input("Username: ")
        password = getpass.getpass("Password: ")
        email = input("Email: ")
        role = input("Role (admin/manager/viewer): ").lower()

        if role not in ['admin', 'manager', 'viewer']:
            print("Invalid role")
            return

        try:
            self.cursor.execute(
                "INSERT INTO users (username, password_hash, role, email) VALUES (%s, %s, %s, %s)",
                (username, password, role, email)  # Store plain password (not secure)
            )
            self.conn.commit()
            print("User added successfully")
        except mysql.connector.Error as err:
            print(f"Error: {err}")

    def add_property(self):
        if self.user_role not in ['admin', 'manager']:
            print("Access denied: Admin or Manager only")
            return

        print("=== Add New Property ===")
        address = input("Address: ")
        city = input("City: ")
        state = input("State: ")
        zip_code = input("Zip Code: ")
        property_type = input("Property Type (apartment/house/commercial): ").lower()
        status = input("Status (available/occupied/maintenance): ").lower()
        monthly_rent = float(input("Monthly Rent: "))

        if property_type not in ['apartment', 'house', 'commercial'] or status not in ['available', 'occupied', 'maintenance']:
            print("Invalid property type or status")
            return

        try:
            self.cursor.execute(
                "INSERT INTO properties (address, city, state, zip_code, property_type, status, monthly_rent) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                (address, city, state, zip_code, property_type, status, monthly_rent)
            )
            self.conn.commit()
            print("Property added successfully")
        except mysql.connector.Error as err:
            print(f"Error: {err}")

    def update_property_status(self):
        if self.user_role not in ['admin', 'manager']:
            print("Access denied: Admin or Manager only")
            return

        property_id = input("Enter Property ID: ")
        new_status = input("New Status (available/occupied/maintenance): ").lower()

        if new_status not in ['available', 'occupied', 'maintenance']:
            print("Invalid status")
            return

        try:
            self.cursor.execute(
                "UPDATE properties SET status = %s WHERE property_id = %s",
                (new_status, property_id)
            )
            self.conn.commit()
            print("Property status updated")
        except mysql.connector.Error as err:
            print(f"Error: {err}")

    def list_properties(self):
        self.cursor.execute("SELECT property_id, address, city, status, monthly_rent FROM properties")
        properties = self.cursor.fetchall()

        print("\n=== Property List ===")
        for prop in properties:
            print(f"ID: {prop[0]}, Address: {prop[1]}, City: {prop[2]}, Status: {prop[3]}, Rent: ${prop[4]}")

    def add_tenant(self):
        if self.user_role not in ['admin', 'manager']:
            print("Access denied: Admin or Manager only")
            return

        print("=== Add New Tenant ===")
        first_name = input("First Name: ")
        last_name = input("Last Name: ")
        email = input("Email: ")
        phone = input("Phone: ")
        property_id = input("Property ID (or leave blank): ") or None
        lease_start = input("Lease Start Date (YYYY-MM-DD, or leave blank): ") or None
        lease_end = input("Lease End Date (YYYY-MM-DD, or leave blank): ") or None

        try:
            self.cursor.execute(
                "INSERT INTO tenants (first_name, last_name, email, phone, property_id, lease_start_date, lease_end_date) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                (first_name, last_name, email, phone, property_id, lease_start, lease_end)
            )
            self.conn.commit()
            print("Tenant added successfully")
        except mysql.connector.Error as err:
            print(f"Error: {err}")

    def record_payment(self):
        if self.user_role not in ['admin', 'manager']:
            print("Access denied: Admin or Manager only")
            return

        print("=== Record Payment ===")
        tenant_id = input("Tenant ID: ")
        property_id = input("Property ID: ")
        amount = float(input("Amount: "))
        payment_date = input("Payment Date (YYYY-MM-DD): ")
        payment_type = input("Payment Type (rent/deposit/fee): ").lower()
        payment_status = input("Payment Status (pending/completed/failed): ").lower()

        if payment_type not in ['rent', 'deposit', 'fee'] or payment_status not in ['pending', 'completed', 'failed']:
            print("Invalid payment type or status")
            return

        try:
            self.cursor.execute(
                "INSERT INTO transactions (tenant_id, property_id, amount, payment_date, payment_status, payment_type) VALUES (%s, %s, %s, %s, %s, %s)",
                (tenant_id, property_id, amount, payment_date, payment_status, payment_type)
            )
            self.conn.commit()
            print("Payment recorded successfully")
        except mysql.connector.Error as err:
            print(f"Error: {err}")

    def view_transactions(self):
        self.cursor.execute(
            "SELECT t.transaction_id, t.tenant_id, t.property_id, t.amount, t.payment_date, t.payment_status, t.payment_type, te.first_name, te.last_name "
            "FROM transactions t JOIN tenants te ON t.tenant_id = te.tenant_id"
        )
        transactions = self.cursor.fetchall()

        print("\n=== Transaction List ===")
        for trans in transactions:
            print(f"ID: {trans[0]}, Tenant: {trans[7]} {trans[8]}, Property ID: {trans[2]}, Amount: ${trans[3]}, Date: {trans[4]}, Status: {trans[5]}, Type: {trans[6]}")

    def main_menu(self):
        while True:
            print("\n=== Real Estate Management System ===")
            print("1. List Properties")
            print("2. Add Property" if self.user_role in ['admin', 'manager'] else "2. [Restricted]")
            print("3. Update Property Status" if self.user_role in ['admin', 'manager'] else "3. [Restricted]")
            print("4. Add Tenant" if self.user_role in ['admin', 'manager'] else "4. [Restricted]")
            print("5. Record Payment" if self.user_role in ['admin', 'manager'] else "5. [Restricted]")
            print("6. View Transactions")
            print("7. Add User" if self.user_role == 'admin' else "7. [Restricted]")
            print("8. Exit")

            choice = input("Enter choice: ")

            if choice == '1':
                self.list_properties()
            elif choice == '2' and self.user_role in ['admin', 'manager']:
                self.add_property()
            elif choice == '3' and self.user_role in ['admin', 'manager']:
                self.update_property_status()
            elif choice == '4' and self.user_role in ['admin', 'manager']:
                self.add_tenant()
            elif choice == '5' and self.user_role in ['admin', 'manager']:
                self.record_payment()
            elif choice == '6':
                self.view_transactions()
            elif choice == '7' and self.user_role == 'admin':
                self.add_user()
            elif choice == '8':
                print("Goodbye!")
                break
            else:
                print("Invalid choice or access denied")

    def run(self):
        if self.login():
            self.main_menu()
        self.cursor.close()
        self.conn.close()

if __name__ == "__main__":
    cli = RealEstateCLI()
    cli.run()