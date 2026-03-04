import tkinter as tk
from tkinter import messagebox, ttk
from authentication import login_user
from database import connect
from inventory import add_item, view_inventory, check_stock_alerts
from billing import generate_bill, view_bills, update_payment_status, create_bill
from appointments import book_appointment, view_appointments, cancel_appointment
from reminders import add_reminder, view_reminders
from datetime import datetime, timedelta

class HospitalGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Hospital Management System")
        self.current_user = None
        self.current_role = None
        connect()  # Ensure database connection
        
        self.setup_login_screen()
        
    def setup_login_screen(self):
        """Setup the login window"""
        self.clear_window()
        self.root.geometry("300x200")
        
        tk.Label(self.root, text="Username").pack(pady=5)
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()
        
        tk.Label(self.root, text="Password").pack(pady=5)
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack()
        
        tk.Button(self.root, text="Login", command=self.handle_login).pack(pady=20)
        
    def handle_login(self):
        """Handle login button click"""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        role = login_user(username, password)
        
        if role:
            self.current_role = role
            messagebox.showinfo("Login Successful", f"Welcome, {role}!")
            self.open_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")
    
    def open_dashboard(self):
        """Open the appropriate dashboard based on user role"""
        self.clear_window()
        self.root.geometry("500x400")
        
        tk.Label(self.root, text=f"{self.current_role} Dashboard", font=('Arial', 14)).pack(pady=10)
        
        if self.current_role == "Admin":
            tk.Button(self.root, text="Manage Inventory", 
                     command=self.open_inventory).pack(pady=5)
            tk.Button(self.root, text="View Billing", 
                     command=self.open_billing).pack(pady=5)
            tk.Button(self.root, text="Manage Appointments", 
                     command=self.open_appointments).pack(pady=5)
            
        elif self.current_role == "Doctor":
            tk.Button(self.root, text="View Appointments", 
                     command=self.open_appointments).pack(pady=5)
            
        elif self.current_role == "Receptionist":
            tk.Button(self.root, text="View Appointments", 
                     command=self.open_appointments).pack(pady=5)
            tk.Button(self.root, text="View Billing", 
                     command=self.open_billing).pack(pady=5)
            
        tk.Button(self.root, text="Logout", 
                 command=self.setup_login_screen).pack(pady=20)
    
    def open_inventory(self):
        """Open inventory management window"""
        inventory_window = tk.Toplevel(self.root)
        inventory_window.title("Inventory Management")
        inventory_window.geometry("500x400")
        
        # List existing items
        items = view_inventory()
        for item in items:
            tk.Label(inventory_window, 
                   text=f"Item: {item[1]}, Quantity: {item[2]}, Price: ${item[3]}").pack()
        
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
            self.open_inventory()  # Refresh view
            
        tk.Button(inventory_window, text="Add Item", 
                 command=add_new_item).pack(pady=10)
    
    def open_billing(self):
        """Open billing management window"""
        billing_window = tk.Toplevel(self.root)
        billing_window.title("Billing Management")
        billing_window.geometry("600x500")
        
        # Create notebook for tabs
        notebook = ttk.Notebook(billing_window)
        notebook.pack(fill='both', expand=True)
        
        # Tab 1: Generate Bill
        tab_generate = ttk.Frame(notebook)
        notebook.add(tab_generate, text="Generate Bill")
        
        tk.Label(tab_generate, text="Appointment ID:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_appointment_id = tk.Entry(tab_generate)
        self.entry_appointment_id.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(tab_generate, text="Medications (comma-separated):").grid(row=1, column=0, padx=5, pady=5)
        self.entry_medications = tk.Entry(tab_generate)
        self.entry_medications.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Button(tab_generate, text="Generate Bill", 
                 command=self.generate_bill_gui).grid(row=2, column=0, columnspan=2, pady=10)
        
        # Tab 2: View Bills
        tab_view = ttk.Frame(notebook)
        notebook.add(tab_view, text="View Bills")
        
        tk.Label(tab_view, text="Patient ID:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_patient_id = tk.Entry(tab_view)
        self.entry_patient_id.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Button(tab_view, text="View Bills", 
                 command=self.view_bills_gui).grid(row=1, column=0, columnspan=2, pady=10)
        
        self.bills_list = tk.Listbox(tab_view, width=70, height=15)
        self.bills_list.grid(row=2, column=0, columnspan=2, padx=10, pady=10)
    
    def generate_bill_gui(self):
        """Handle bill generation"""
        appointment_id = self.entry_appointment_id.get()
        medications = [m.strip() for m in self.entry_medications.get().split(",")]
        
        try:
            bill_id, total_cost, medication_details = create_bill(appointment_id, medications)
            
            bill_details = f"Bill ID: {bill_id}\nTotal Cost: ${total_cost:.2f}\nMedications:\n"
            for med, price in medication_details:
                bill_details += f"{med}: ${price:.2f}\n"
            
            messagebox.showinfo("Bill Generated", bill_details)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate bill: {str(e)}")
    
    def view_bills_gui(self):
        """Handle viewing bills"""
        patient_id = self.entry_patient_id.get()
        
        try:
            bills = view_bills(patient_id)
            self.bills_list.delete(0, tk.END)
            
            for bill in bills:
                bill_info = (f"Bill ID: {bill[0]}, Patient: {bill[1]}, "
                           f"Amount: ${bill[3]:.2f}, Status: {bill[4]}, "
                           f"Date: {bill[5]}")
                self.bills_list.insert(tk.END, bill_info)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch bills: {str(e)}")
    
    def open_appointments(self):
        """Open appointments management window"""
        appointments_window = tk.Toplevel(self.root)
        appointments_window.title("Appointments Management")
        appointments_window.geometry("600x500")
        
        # Create notebook for tabs
        notebook = ttk.Notebook(appointments_window)
        notebook.pack(fill='both', expand=True)
        
        # Tab 1: View Appointments
        tab_view = ttk.Frame(notebook)
        notebook.add(tab_view, text="View Appointments")
        
        # List existing appointments
        appointments = view_appointments(1, self.current_role)
        for appt in appointments:
            tk.Label(tab_view, 
                   text=f"Appt ID: {appt[0]}, Date: {appt[3]}, Reason: {appt[4]}").pack()
        
        # Tab 2: Book Appointment
        tab_book = ttk.Frame(notebook)
        notebook.add(tab_book, text="Book Appointment")
        
        tk.Label(tab_book, text="Patient ID:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_patient_id = tk.Entry(tab_book)
        self.entry_patient_id.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(tab_book, text="Doctor ID:").grid(row=1, column=0, padx=5, pady=5)
        self.entry_doctor_id = tk.Entry(tab_book)
        self.entry_doctor_id.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(tab_book, text="Date (YYYY-MM-DD):").grid(row=2, column=0, padx=5, pady=5)
        self.entry_date = tk.Entry(tab_book)
        self.entry_date.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(tab_book, text="Reason:").grid(row=3, column=0, padx=5, pady=5)
        self.entry_reason = tk.Entry(tab_book)
        self.entry_reason.grid(row=3, column=1, padx=5, pady=5)
        
        tk.Button(tab_book, text="Book Appointment", 
                 command=self.book_appointment_gui).grid(row=4, column=0, columnspan=2, pady=10)
    
    def book_appointment_gui(self):
        """Handle appointment booking"""
        try:
            patient_id = int(self.entry_patient_id.get())
            doctor_id = int(self.entry_doctor_id.get())
            date = self.entry_date.get()
            reason = self.entry_reason.get()
            
            response = book_appointment(patient_id, doctor_id, date, reason)
            messagebox.showinfo("Appointment", response)
        except ValueError:
            messagebox.showerror("Error", "Please enter valid IDs (numbers)")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to book appointment: {str(e)}")
    
    def clear_window(self):
        """Clear all widgets from the root window"""
        for widget in self.root.winfo_children():
            widget.destroy()

def launch_gui():
    app = HospitalGUI()
    app.root.mainloop()

if __name__ == "__main__":
    launch_gui()