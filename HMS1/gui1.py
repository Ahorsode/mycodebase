import tkinter as tk
from tkinter import messagebox
from authentication import login_user
from database import connect
from inventory import add_item, view_inventory, check_stock_alerts
from billing import generate_bill, view_bills, update_payment_status
from appointments import book_appointment, view_appointments, cancel_appointment

# Ensure database is connected at app start
connect()

import tkinter as tk
from tkinter import messagebox
from reminders import add_reminder, view_reminders
from datetime import datetime, timedelta


import tkinter as tk
from tkinter import messagebox
from billing import create_bill, view_bills

# Function to create bill (triggered by the "Generate Bill" button)
def generate_bill_gui():
    appointment_id = entry_appointment_id.get()  # Get the appointment ID (as input)
    medications = entry_medications.get().split(",")  # Medications entered as comma-separated values

    # Call create_bill to generate the bill
    bill_id, total_cost, medication_details = create_bill(appointment_id, medications)
    
    # Display the generated bill in a message box
    bill_details = f"Bill ID: {bill_id}\nTotal Cost: {total_cost}\nMedications:\n"
    for med, price in medication_details:
        bill_details += f"{med}: ${price}\n"
    
    messagebox.showinfo("Bill Generated", bill_details)

# Function to view a patient's bills (triggered by the "View Bills" button)
def view_bills_gui():
    patient_id = entry_patient_id.get()  # Get the patient ID (as input)
    
    # Fetch and display bills
    bills = view_bills(patient_id)
    bills_list.delete(0, tk.END)  # Clear current list in the listbox
    
    for bill in bills:
        bill_info = f"Bill ID: {bill[0]}, Total Cost: {bill[3]}, Date: {bill[4]}"
        bills_list.insert(tk.END, bill_info)

# Main GUI window
root = tk.Tk()
root.title("Hospital Management System")

# Frame for Billing
frame_billing = tk.Frame(root)
frame_billing.pack(padx=10, pady=10)

# Label and Entry for Appointment ID
label_appointment_id = tk.Label(frame_billing, text="Appointment ID:")
label_appointment_id.grid(row=0, column=0)
entry_appointment_id = tk.Entry(frame_billing)
entry_appointment_id.grid(row=0, column=1)

# Label and Entry for Medications (comma-separated)
label_medications = tk.Label(frame_billing, text="Medications (comma-separated):")
label_medications.grid(row=1, column=0)
entry_medications = tk.Entry(frame_billing)
entry_medications.grid(row=1, column=1)

# Button to generate the bill
button_generate_bill = tk.Button(frame_billing, text="Generate Bill", command=generate_bill_gui)
button_generate_bill.grid(row=2, column=0, columnspan=2, pady=10)

# Label and Entry for Patient ID (to view bills)
label_patient_id = tk.Label(frame_billing, text="Patient ID:")
label_patient_id.grid(row=3, column=0)
entry_patient_id = tk.Entry(frame_billing)
entry_patient_id.grid(row=3, column=1)

# Button to view bills
button_view_bills = tk.Button(frame_billing, text="View Bills", command=view_bills_gui)
button_view_bills.grid(row=4, column=0, columnspan=2, pady=10)

# Listbox to display bills
bills_list = tk.Listbox(root, width=50, height=10)
bills_list.pack(padx=10, pady=10)

# Start the main loop for GUI
root.mainloop()


# Function to add reminder (triggered by the "Add Reminder" button)
def add_reminder_gui():
    appointment_id = entry_appointment_id.get()  # Get the appointment ID (as input)
    reminder_time = datetime.now() + timedelta(days=int(entry_days.get()))  # Get reminder time (e.g., 1 day before)

    # Add reminder to the database
    response = add_reminder(appointment_id, reminder_time)
    messagebox.showinfo("Reminder", response)

# Function to view reminders (triggered by the "View Reminders" button)
def view_reminders_gui():
    reminders = view_reminders()
    reminders_list.delete(0, tk.END)  # Clear current list in the listbox
    
    for reminder in reminders:
        reminder_info = f"Appointment ID: {reminder[0]}, Reminder Time: {reminder[2]}"
        reminders_list.insert(tk.END, reminder_info)

# Main GUI window
root = tk.Tk()
root.title("Hospital Management System")

# Create a frame for reminders
frame_reminders = tk.Frame(root)
frame_reminders.pack(padx=10, pady=10)

# Label for Appointment ID
label_appointment_id = tk.Label(frame_reminders, text="Appointment ID:")
label_appointment_id.grid(row=0, column=0)

# Entry for Appointment ID
entry_appointment_id = tk.Entry(frame_reminders)
entry_appointment_id.grid(row=0, column=1)

# Label for days before the appointment (reminder time)
label_days = tk.Label(frame_reminders, text="Days before appointment:")
label_days.grid(row=1, column=0)

# Entry for number of days
entry_days = tk.Entry(frame_reminders)
entry_days.grid(row=1, column=1)

# Button to add reminder
button_add_reminder = tk.Button(frame_reminders, text="Add Reminder", command=add_reminder_gui)
button_add_reminder.grid(row=2, column=0, columnspan=2, pady=10)

# Button to view reminders
button_view_reminders = tk.Button(frame_reminders, text="View Reminders", command=view_reminders_gui)
button_view_reminders.grid(row=3, column=0, columnspan=2, pady=10)

# Listbox to display reminders
reminders_list = tk.Listbox(root, width=50, height=10)
reminders_list.pack(padx=10, pady=10)

# Start the main loop for GUI
root.mainloop()


# ====== Login Handler ======
def handle_login():
    username = username_entry.get()
    password = password_entry.get()
    
    role = login_user(username, password)
    
    if role:
        messagebox.showinfo("Login Successful", f"Welcome, {role}!")
        open_dashboard(role)
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

# ====== Dashboard Based on Role ======
def open_dashboard(role):
    dashboard = tk.Toplevel(root)
    dashboard.title(f"{role} Dashboard")
    dashboard.geometry("500x400")

    if role == "Admin":
        tk.Label(dashboard, text="Admin Dashboard").pack(pady=10)
        tk.Button(dashboard, text="Manage Inventory", command=open_inventory).pack(pady=10)
        tk.Button(dashboard, text="View Billing", command=open_billing).pack(pady=10)
        tk.Button(dashboard, text="Manage Appointments", command=open_appointments).pack(pady=10)
    elif role == "Doctor":
        tk.Label(dashboard, text="Doctor Dashboard").pack(pady=10)
        tk.Button(dashboard, text="View Appointments", command=open_appointments).pack(pady=10)
    elif role == "Receptionist":
        tk.Label(dashboard, text="Receptionist Dashboard").pack(pady=10)
        tk.Button(dashboard, text="View Appointments", command=open_appointments).pack(pady=10)
        tk.Button(dashboard, text="View Billing", command=open_billing).pack(pady=10)

# ====== Inventory Interface ======
def open_inventory():
    inventory_window = tk.Toplevel(root)
    inventory_window.title("Inventory Management")
    inventory_window.geometry("500x400")
    
    # List existing items in inventory
    items = view_inventory()
    for item in items:
        tk.Label(inventory_window, text=f"Item: {item[1]}, Quantity: {item[2]}, Price: ${item[3]}").pack()

    # Add item form
    tk.Label(inventory_window, text="Add New Item").pack(pady=5)
    name_entry = tk.Entry(inventory_window)
    name_entry.pack(pady=5)
    quantity_entry = tk.Entry(inventory_window)
    quantity_entry.pack(pady=5)
    price_entry = tk.Entry(inventory_window)
    price_entry.pack(pady=5)
    
    def add_new_item():
        name = name_entry.get()
        quantity = int(quantity_entry.get())
        price = float(price_entry.get())
        response = add_item(name, quantity, price)
        messagebox.showinfo("Inventory", response)
        inventory_window.destroy()

    tk.Button(inventory_window, text="Add Item", command=add_new_item).pack(pady=10)

# ====== Billing Interface ======
def open_billing():
    billing_window = tk.Toplevel(root)
    billing_window.title("Billing Management")
    billing_window.geometry("500x400")
    
    # Display bills for a specific patient
    bills = view_bills(1)  # Example: View bills for patient with ID 1
    for bill in bills:
        tk.Label(billing_window, text=f"Bill ID: {bill[0]}, Amount: ${bill[2]}, Status: {bill[3]}").pack()

    # Generate bill form
    tk.Label(billing_window, text="Generate Bill").pack(pady=5)
    amount_entry = tk.Entry(billing_window)
    amount_entry.pack(pady=5)
    
    def generate_new_bill():
        amount = float(amount_entry.get())
        response = generate_bill(1, amount)  # Example: Generate a bill for patient ID 1
        messagebox.showinfo("Billing", response)
        billing_window.destroy()

    tk.Button(billing_window, text="Generate Bill", command=generate_new_bill).pack(pady=10)

# ====== Appointment Interface ======
def open_appointments():
    appointments_window = tk.Toplevel(root)
    appointments_window.title("Appointments Management")
    appointments_window.geometry("500x400")
    
    # List existing appointments
    appointments = view_appointments(1, "Receptionist")  # Example: View appointments for patient with ID 1
    for appt in appointments:
        tk.Label(appointments_window, text=f"Appt ID: {appt[0]}, Date: {appt[3]}, Reason: {appt[4]}").pack()

    # Book appointment form
    tk.Label(appointments_window, text="Book New Appointment").pack(pady=5)
    date_entry = tk.Entry(appointments_window)
    date_entry.pack(pady=5)
    reason_entry = tk.Entry(appointments_window)
    reason_entry.pack(pady=5)
    
    def book_new_appointment():
        date = date_entry.get()
        reason = reason_entry.get()
        response = book_appointment(1, 1, date, reason)  # Example: Book for patient 1 with doctor 1
        messagebox.showinfo("Appointments", response)
        appointments_window.destroy()

    tk.Button(appointments_window, text="Book Appointment", command=book_new_appointment).pack(pady=10)

# ====== GUI Setup ======
root = tk.Tk()
root.title("Hospital Management Login")
root.geometry("300x200")

tk.Label(root, text="Username").pack(pady=5)
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password").pack(pady=5)
password_entry = tk.Entry(root, show="*")
password_entry.pack()

tk.Button(root, text="Login", command=handle_login).pack(pady=20)

root.mainloop()
