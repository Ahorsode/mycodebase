from database import execute_query, fetch_all, fetch_one
from datetime import datetime

# ========== Book an Appointment ==========
def book_appointment(patient_id, doctor_id, appointment_date, reason):
    """
    Book an appointment by inserting it into the appointments table.
    """
    query = """
    INSERT INTO appointments (patient_id, doctor_id, appointment_date, reason)
    VALUES (%s, %s, %s, %s)
    """
    execute_query(query, (patient_id, doctor_id, appointment_date, reason))
    return "Appointment booked successfully."

# ========== View Appointments ==========
# def view_appointments(user_id, role):
#     """
#     View appointments for a given user (based on role).
#     - Admin can see all appointments.
#     - Doctor can see their appointments.
#     - Receptionist can see patient appointments.
#     """
#     if role == "Admin":
#         query = "SELECT * FROM appointments"
#     elif role == "Doctor":
#         query = "SELECT * FROM appointments WHERE doctor_id = %s"
#         return fetch_all(query, (user_id,))
#     elif role == "Receptionist":
#         query = "SELECT * FROM appointments WHERE patient_id = %s"
#         return fetch_all(query, (user_id,))
#     return []


def view_appointments(user_id, role):
    if role == "Admin":
        query = "SELECT * FROM appointments"
        return fetch_all(query)
    elif role == "Doctor":
        query = "SELECT * FROM appointments WHERE doctor_id = %s"
        return fetch_all(query, (user_id,))
    elif role == "Receptionist":
        query = "SELECT * FROM appointments WHERE patient_id = %s"
        return fetch_all(query, (user_id,))
    return []
# ========== Cancel an Appointment ==========
def cancel_appointment(appointment_id):
    """
    Cancel an appointment by deleting it from the database.
    """
    query = "DELETE FROM appointments WHERE appointment_id = %s"
    execute_query(query, (appointment_id,))
    return "Appointment canceled successfully."
