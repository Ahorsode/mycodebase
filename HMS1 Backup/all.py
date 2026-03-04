import tkinter as tk
from tkinter import messagebox
import mysql.connector
from datetime import datetime, timedelta

# ====== Database Connection ======
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="hospital_management"
)
cursor = db.cursor()

# ====== Login Function ======
def login():
    username = username_entry.get()
    password = password_entry.get()

    cursor.execute("SELECT user_id, role FROM users WHERE username=%s AND password=%s", (username, password))
    result = cursor.fetchone()

    if result:
        user_id, role = result
        messagebox.showinfo("Login Successful", f"Welcome, {role}")
        open_dashboard(role)
    else:
        messagebox.showerror("Login Failed", "Invalid credentials")

# ====== Appointment Booking ======
def book_appointment():
    try:
        cursor.execute("INSERT INTO appointments (patient_id, doctor_id, appointment_date, reason) VALUES (%s, %s, %s, %s)",
                       (1, 1, datetime.now() + timedelta(days=1), "Routine Checkup"))
        db.commit()
        messagebox.showinfo("Booked", "Appointment booked with reminder set.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# ====== Inventory Check ======
def check_inventory():
    cursor.execute("SELECT name, quantity FROM pharmacy_inventory WHERE quantity < 10")
    low_stock = cursor.fetchall()
    if low_stock:
        alert = "\n".join([f"{name}: {qty}" for name, qty in low_stock])
        messagebox.showwarning("Low Stock", f"Low inventory:\n{alert}")
    else:
        messagebox.showinfo("Stock", "Inventory is sufficient.")

# ====== Billing System ======
def generate_bill():
    try:
        patient_id = 1
        amount = 150.00
        cursor.execute("INSERT INTO billing (patient_id, amount, payment_status, bill_date) VALUES (%s, %s, %s, %s)",
                       (patient_id, amount, "Pending", datetime.today()))
        db.commit()
        messagebox.showinfo("Billing", f"Bill generated: ${amount}")
    except Exception as e:
        messagebox.showerror("Billing Error", str(e))

# ====== GUI Setup ======
root = tk.Tk()
root.title("Hospital Management System")

tk.Label(root, text="Username").grid(row=0, column=0)
username_entry = tk.Entry(root)
username_entry.grid(row=0, column=1)

tk.Label(root, text="Password").grid(row=1, column=0)
password_entry = tk.Entry(root, show="*")
password_entry.grid(row=1, column=1)

tk.Button(root, text="Login", command=login).grid(row=2, columnspan=2)

# ====== Role-based Dashboard ======
def open_dashboard(role):
    dashboard = tk.Toplevel(root)
    dashboard.title(f"{role} Dashboard")

    if role == "Receptionist":
        tk.Button(dashboard, text="Book Appointment", command=book_appointment).pack(pady=5)
    elif role == "Admin":
        tk.Button(dashboard, text="Check Inventory", command=check_inventory).pack(pady=5)
        tk.Button(dashboard, text="Generate Bill", command=generate_bill).pack(pady=5)
    elif role == "Doctor":
        tk.Label(dashboard, text="Doctor dashboard (view patients, appointments, etc.)").pack(pady=10)

root.mainloop()
