from database import execute_query, fetch_all, fetch_one
from datetime import datetime
import mysql.connector
from datetime import datetime

# Connect to the MySQL database
def connect_to_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="hospital_management"
    )


def create_bill(appointment_id, medications):
    # Get appointment details
    query = "SELECT patient_id FROM appointments WHERE appointment_id = %s"
    appointment = fetch_one(query, (appointment_id,))
    if not appointment:
        return None
    
    patient_id = appointment[0]
    
    # Calculate total cost
    total_cost = 0
    medication_details = []
    for med in medications:
        query = "SELECT price FROM pharmacy_inventory WHERE medication_name = %s"
        result = fetch_one(query, (med,))
        if result:
            total_cost += result[0]
            medication_details.append((med, result[0]))
    
    # Insert bill
    query = """
    INSERT INTO billing (patient_id, appointment_id, total_cost, bill_date, payment_status)
    VALUES (%s, %s, %s, %s, 'Pending')
    """
    execute_query(query, (patient_id, appointment_id, total_cost, datetime.now()))
    
    # Get bill_id and insert details
    bill_id = fetch_one("SELECT LAST_INSERT_ID()")[0]
    
    for med, price in medication_details:
        query = """
        INSERT INTO billing_details (bill_id, medication_name, price)
        VALUES (%s, %s, %s)
        """
        execute_query(query, (bill_id, med, price))
    
    return bill_id, total_cost, medication_details
# Function to create a bill for a patient after an appointment

def create_bill(appointment_id, medications):
    db = connect_to_db()
    cursor = db.cursor()

    # Get the patient details
    cursor.execute("SELECT * FROM appointments WHERE appointment_id = %s", (appointment_id,))
    appointment = cursor.fetchone()
    patient_id = appointment[1]  # Assuming patient_id is the second field
    
    # Calculate the total cost
    total_cost = 0
    medication_details = []
    for medication in medications:
        # Fetch medication price from the database
        cursor.execute("SELECT price FROM pharmacy_inventory WHERE medication_name = %s", (medication,))
        medication_price = cursor.fetchone()
        if medication_price:
            total_cost += medication_price[0]
            medication_details.append((medication, medication_price[0]))

    # Insert the bill into the database
    bill_date = datetime.now()
    cursor.execute(
        "INSERT INTO billing (patient_id, appointment_id, total_cost, bill_date) VALUES (%s, %s, %s, %s)",
        (patient_id, appointment_id, total_cost, bill_date)
    )
    db.commit()

    # Get the generated bill ID
    cursor.execute("SELECT LAST_INSERT_ID()")
    bill_id = cursor.fetchone()[0]
    
    # Insert each prescribed medication into the bill details
    for medication, price in medication_details:
        cursor.execute(
            "INSERT INTO billing_details (bill_id, medication_name, price) VALUES (%s, %s, %s)",
            (bill_id, medication, price)
        )
    
    db.commit()
    db.close()

    return bill_id, total_cost, medication_details


# Function to fetch and view bills for a patient
def view_bills(patient_id):
    db = connect_to_db()
    cursor = db.cursor()
    
    cursor.execute("SELECT * FROM billing WHERE patient_id = %s", (patient_id,))
    bills = cursor.fetchall()
    
    db.close()
    return bills


# ========== Generate Bill ==========
def generate_bill(patient_id, amount):
    """
    Generate a new bill for the patient.
    The bill will be created with a "Pending" payment status.
    """
    bill_date = datetime.now()
    payment_status = "Pending"
    
    query = """
    INSERT INTO billing (patient_id, amount, payment_status, bill_date)
    VALUES (%s, %s, %s, %s)
    """
    execute_query(query, (patient_id, amount, payment_status, bill_date))
    return f"Bill generated: ${amount}"

# ========== View Bills ==========
def view_bills(patient_id):
    """
    View all bills for a given patient.
    Returns a list of bills with details (amount, status, etc.)
    """
    query = "SELECT * FROM billing WHERE patient_id = %s"
    bills = fetch_all(query, (patient_id,))
    return bills

# ========== Update Payment Status ==========
def update_payment_status(bill_id, status):
    """
    Update the payment status of a bill (e.g., mark as 'Paid').
    """
    if status not in ["Paid", "Pending"]:
        return "Invalid status."
    
    query = "UPDATE billing SET payment_status = %s WHERE bill_id = %s"
    execute_query(query, (status, bill_id))
    return f"Bill {bill_id} payment status updated to {status}."
