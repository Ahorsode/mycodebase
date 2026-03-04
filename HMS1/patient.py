from database import execute_query, fetch_all, fetch_one, get_last_insert_id
from datetime import datetime

def create_patient(full_name, dob, gender, contact, address):
    query = """
    INSERT INTO patients (full_name, date_of_birth, gender, contact_number, address)
    VALUES (%s, %s, %s, %s, %s)
    """
    execute_query(query, (full_name, dob, gender, contact, address))
    return get_last_insert_id()

def search_patients(search_term):
    query = """
    SELECT * FROM patients 
    WHERE full_name LIKE %s 
    OR contact_number LIKE %s 
    OR patient_id = %s
    """
    return fetch_all(query, (f"%{search_term}%", f"%{search_term}%", search_term))

def get_patient(patient_id):
    query = "SELECT * FROM patients WHERE patient_id = %s"
    return fetch_one(query, (patient_id,))