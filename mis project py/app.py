from flask import Flask, jsonify, request, send_file
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from sqlalchemy import text
import os

app = Flask(__name__)

# Database configuration for XAMPP's MySQL
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/hospital_management_system_MIS'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Serve index.html
@app.route('/')
def serve_index():
    return send_file('index.html')

# API endpoints
@app.route('/api/<resource>/<action>', methods=['GET', 'POST'])
def handle_api(resource, action):
    try:
        if resource == 'admissions':
            if action == 'list':
                result = db.session.execute(text("""
                    SELECT a.admission_id, 
                           CONCAT(p.first_name, ' ', p.last_name) as patient_name,
                           r.room_number,
                           CONCAT(d.first_name, ' ', d.last_name) as doctor_name,
                           a.admission_date, 
                           a.discharge_date
                    FROM admissions a
                    JOIN patients p ON a.patient_id = p.patient_id
                    JOIN rooms r ON a.room_id = r.room_id
                    JOIN doctors d ON a.doctor_id = d.doctor_id
                """)).fetchall()
                admissions = [dict(row) for row in result]
                return jsonify(admissions)
            elif action == 'countActive':
                result = db.session.execute(text("SELECT COUNT(*) as active_admissions FROM admissions WHERE discharge_date IS NULL")).fetchone()
                return jsonify(dict(result))
            else:
                return jsonify({'success': False, 'message': 'Invalid action'})

        elif resource == 'appointments':
            if action == 'list':
                result = db.session.execute(text("""
                    SELECT a.appointment_id, 
                           CONCAT(p.first_name, ' ', p.last_name) as patient_name,
                           CONCAT(d.first_name, ' ', d.last_name) as doctor_name,
                           dep.department_name,
                           a.appointment_date, 
                           a.status,
                           a.reason
                    FROM appointments a
                    JOIN patients p ON a.patient_id = p.patient_id
                    JOIN doctors d ON a.doctor_id = d.doctor_id
                    JOIN departments dep ON a.department_id = dep.department_id
                """)).fetchall()
                appointments = [dict(row) for row in result]
                return jsonify(appointments)
            elif action == 'countToday':
                today = datetime.today().strftime('%Y-%m-%d')
                result = db.session.execute(text("""
                    SELECT COUNT(*) as appointments_today 
                    FROM appointments 
                    WHERE DATE(appointment_date) = :today
                """), {'today': today}).fetchone()
                return jsonify(dict(result))
            else:
                return jsonify({'success': False, 'message': 'Invalid action'})

        elif resource == 'billing':
            if action == 'list':
                result = db.session.execute(text("""
                    SELECT b.bill_id, 
                           CONCAT(p.first_name, ' ', p.last_name) as patient_name,
                           b.total_amount, 
                           b.payment_status, 
                           b.bill_date
                    FROM billing b
                    JOIN patients p ON b.patient_id = p.patient_id
                """)).fetchall()
                bills = [dict(row) for row in result]
                return jsonify(bills)
            else:
                return jsonify({'success': False, 'message': 'Invalid action'})

        elif resource == 'departments':
            if action == 'list':
                result = db.session.execute(text("""
                    SELECT d.department_id, d.department_name, 
                           CONCAT(doc.first_name, ' ', doc.last_name) as head_doctor_name, 
                           d.description
                    FROM departments d
                    LEFT JOIN doctors doc ON d.head_doctor_id = doc.doctor_id
                """)).fetchall()
                departments = [dict(row) for row in result]
                return jsonify(departments)
            else:
                return jsonify({'success': False, 'message': 'Invalid action'})

        elif resource == 'doctors':
            if action == 'list':
                result = db.session.execute(text("""
                    SELECT d.doctor_id, d.first_name, d.last_name, d.specialty, 
                           dep.department_name, d.email, d.phone
                    FROM doctors d
                    LEFT JOIN departments dep ON d.department_id = dep.department_id
                """)).fetchall()
                doctors = [dict(row) for row in result]
                return jsonify(doctors)
            elif action == 'add' and request.method == 'POST':
                data = request.get_json()
                if not all(key in data for key in ['first_name', 'last_name', 'email']):
                    return jsonify({'success': False, 'message': 'Missing required fields'})
                db.session.execute(text("""
                    INSERT INTO doctors (first_name, last_name, specialty, department_id, email, phone, hire_date)
                    VALUES (:first_name, :last_name, :specialty, :department_id, :email, :phone, CURDATE())
                """), {
                    'first_name': data['first_name'],
                    'last_name': data['last_name'],
                    'specialty': data.get('specialty'),
                    'department_id': data.get('department_id') or None,
                    'email': data['email'],
                    'phone': data.get('phone')
                })
                db.session.commit()
                return jsonify({'success': True})
            else:
                return jsonify({'success': False, 'message': 'Invalid action'})

        elif resource == 'inventory':
            if action == 'list':
                result = db.session.execute(text("""
                    SELECT item_id, item_name, item_type, quantity, unit_price, expiry_date
                    FROM inventory
                """)).fetchall()
                items = [dict(row) for row in result]
                return jsonify(items)
            elif action == 'countLow':
                result = db.session.execute(text("SELECT COUNT(*) as low_inventory FROM inventory WHERE quantity < 10")).fetchone()
                return jsonify(dict(result))
            else:
                return jsonify({'success': False, 'message': 'Invalid action'})

        elif resource == 'medical_records':
            if action == 'list':
                result = db.session.execute(text("""
                    SELECT mr.record_id, 
                           CONCAT(p.first_name, ' ', p.last_name) as patient_name,
                           CONCAT(d.first_name, ' ', d.last_name) as doctor_name,
                           mr.visit_date, 
                           mr.diagnosis
                    FROM medical_records mr
                    JOIN patients p ON mr.patient_id = p.patient_id
                    JOIN doctors d ON mr.doctor_id = d.doctor_id
                """)).fetchall()
                records = [dict(row) for row in result]
                return jsonify(records)
            else:
                return jsonify({'success': False, 'message': 'Invalid action'})

        elif resource == 'patients':
            if action == 'list':
                result = db.session.execute(text("""
                    SELECT patient_id, first_name, last_name, date_of_birth, gender, email, phone, address, blood_group, emergency_contact
                    FROM patients
                """)).fetchall()
                patients = [dict(row) for row in result]
                return jsonify(patients)
            elif action == 'count':
                result = db.session.execute(text("SELECT COUNT(*) as total_patients FROM patients")).fetchone()
                return jsonify(dict(result))
            elif action == 'add' and request.method == 'POST':
                data = request.get_json()
                if not all(key in data for key in ['first_name', 'date_of_birth', 'gender']):
                    return jsonify({'success': False, 'message': 'Missing required fields'})
                db.session.execute(text("""
                    INSERT INTO patients (first_name, last_name, date_of_birth, gender, email, phone, address, blood_group, emergency_contact)
                    VALUES (:first_name, :last_name, :date_of_birth, :gender, :email, :phone, :address, :blood_group, :emergency_contact)
                """), {
                    'first_name': data['first_name'],
                    'last_name': data.get('last_name') or None,
                    'date_of_birth': data['date_of_birth'],
                    'gender': data['gender'],
                    'email': data.get('email') or None,
                    'phone': data.get('phone') or None,
                    'address': data.get('address') or None,
                    'blood_group': data.get('blood_group') or None,
                    'emergency_contact': data.get('emergency_contact') or None
                })
                db.session.commit()
                return jsonify({'success': True})
            else:
                return jsonify({'success': False, 'message': 'Invalid action'})

        elif resource == 'rooms':
            if action == 'list':
                result = db.session.execute(text("""
                    SELECT r.room_id, r.room_number, r.room_type, 
                           d.department_name, r.status
                    FROM rooms r
                    LEFT JOIN departments d ON r.department_id = d.department_id
                """)).fetchall()
                rooms = [dict(row) for row in result]
                return jsonify(rooms)
            elif action == 'countAvailable':
                result = db.session.execute(text("SELECT COUNT(*) as available_rooms FROM rooms WHERE status = 'Available'")).fetchone()
                return jsonify(dict(result))
            else:
                return jsonify({'success': False, 'message': 'Invalid action'})

        elif resource == 'staff':
            if action == 'list':
                result = db.session.execute(text("""
                    SELECT staff_id, first_name, last_name, role, email, phone
                    FROM staff
                """)).fetchall()
                staff = [dict(row) for row in result]
                return jsonify(staff)
            else:
                return jsonify({'success': False, 'message': 'Invalid action'})

        else:
            return jsonify({'success': False, 'message': 'Invalid resource'})

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'Database error: {str(e)}'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)