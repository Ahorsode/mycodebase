from flask import Flask, render_template, request, redirect, url_for, jsonify
import mysql.connector
from datetime import datetime

app = Flask(__name__)

# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'hospital_management_system_MIS'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/')
def index():
    return render_template('index.html')

# Doctors Routes
@app.route('/doctors')
def doctors():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Get doctors with department names
    cursor.execute('''
        SELECT d.*, dep.department_name 
        FROM doctors d 
        LEFT JOIN departments dep ON d.department_id = dep.department_id
    ''')
    doctors = cursor.fetchall()
    
    # Get departments for dropdown
    cursor.execute('SELECT * FROM departments')
    departments = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('doctors.html', doctors=doctors, departments=departments)

@app.route('/add_doctor', methods=['POST'])
def add_doctor():
    data = request.form
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO doctors (first_name, last_name, specialty, department_id, email, phone, hire_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    ''', (
        data['first_name'], 
        data['last_name'], 
        data['specialty'], 
        data['department_id'], 
        data['email'], 
        data['phone'], 
        data['hire_date']
    ))
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for('doctors'))

# Patients Routes
@app.route('/patients')
def patients():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM patients')
    patients = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('patients.html', patients=patients)

@app.route('/add_patient', methods=['POST'])
def add_patient():
    data = request.form
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO patients (first_name, last_name, date_of_birth, gender, email, phone, 
                             address, blood_group, emergency_contact)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    ''', (
        data['first_name'], 
        data['last_name'], 
        data['date_of_birth'], 
        data['gender'], 
        data['email'], 
        data['phone'], 
        data['address'], 
        data['blood_group'], 
        data['emergency_contact']
    ))
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for('patients'))

# Appointments Routes
@app.route('/appointments')
def appointments():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute('''
        SELECT a.*, p.first_name as patient_first_name, p.last_name as patient_last_name,
               d.first_name as doctor_first_name, d.last_name as doctor_last_name,
               dep.department_name
        FROM appointments a
        JOIN patients p ON a.patient_id = p.patient_id
        JOIN doctors d ON a.doctor_id = d.doctor_id
        JOIN departments dep ON a.department_id = dep.department_id
    ''')
    appointments = cursor.fetchall()
    
    cursor.execute('SELECT * FROM patients')
    patients = cursor.fetchall()
    
    cursor.execute('SELECT * FROM doctors')
    doctors = cursor.fetchall()
    
    cursor.execute('SELECT * FROM departments')
    departments = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('appointments.html', 
                         appointments=appointments,
                         patients=patients,
                         doctors=doctors,
                         departments=departments)

@app.route('/add_appointment', methods=['POST'])
def add_appointment():
    data = request.form
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO appointments (patient_id, doctor_id, department_id, appointment_date, status, reason)
        VALUES (%s, %s, %s, %s, %s, %s)
    ''', (
        data['patient_id'], 
        data['doctor_id'], 
        data['department_id'], 
        data['appointment_date'], 
        'Scheduled', 
        data['reason']
    ))
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for('appointments'))

# Medical Records Routes
@app.route('/medical_records')
def medical_records():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute('''
        SELECT m.*, p.first_name as patient_first_name, p.last_name as patient_last_name,
               d.first_name as doctor_first_name, d.last_name as doctor_last_name
        FROM medical_records m
        JOIN patients p ON m.patient_id = p.patient_id
        JOIN doctors d ON m.doctor_id = d.doctor_id
    ''')
    records = cursor.fetchall()
    
    cursor.execute('SELECT * FROM patients')
    patients = cursor.fetchall()
    
    cursor.execute('SELECT * FROM doctors')
    doctors = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('medical_records.html', 
                         records=records,
                         patients=patients,
                         doctors=doctors)

@app.route('/add_medical_record', methods=['POST'])
def add_medical_record():
    data = request.form
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO medical_records (patient_id, doctor_id, visit_date, diagnosis, treatment, prescription, notes)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    ''', (
        data['patient_id'], 
        data['doctor_id'], 
        data['visit_date'], 
        data['diagnosis'], 
        data['treatment'], 
        data['prescription'], 
        data['notes']
    ))
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for('medical_records'))

# Billing Routes
@app.route('/billing')
def billing():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute('''
        SELECT b.*, p.first_name as patient_first_name, p.last_name as patient_last_name,
               a.appointment_date
        FROM billing b
        JOIN patients p ON b.patient_id = p.patient_id
        LEFT JOIN appointments a ON b.appointment_id = a.appointment_id
    ''')
    bills = cursor.fetchall()
    
    cursor.execute('SELECT * FROM patients')
    patients = cursor.fetchall()
    
    cursor.execute('SELECT * FROM appointments')
    appointments = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('billing.html', 
                         bills=bills,
                         patients=patients,
                         appointments=appointments)

@app.route('/add_bill', methods=['POST'])
def add_bill():
    data = request.form
    conn = get_db_connection()
    cursor = conn.cursor()
    
    appointment_id = data['appointment_id'] if data['appointment_id'] else None
    
    cursor.execute('''
        INSERT INTO billing (patient_id, appointment_id, total_amount, payment_status, 
                           payment_method, bill_date)
        VALUES (%s, %s, %s, %s, %s, %s)
    ''', (
        data['patient_id'], 
        appointment_id, 
        data['total_amount'], 
        data['payment_status'], 
        data['payment_method'], 
        data['bill_date']
    ))
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for('billing'))

if __name__ == '__main__':
    app.run(debug=True)