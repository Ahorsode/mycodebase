import tkinter as tk
from tkinter import messagebox
import mysql.connector

# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'your_username',
    'password': 'your_password',
    'database': 'hospital_db'
}

class HospitalLogin:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Staff Login")
        self.root.geometry("350x220")
        
        # Database connection
        self.connection = mysql.connector.connect(**db_config)
        self.cursor = self.connection.cursor()

        # GUI Elements
        self.create_widgets()
        
    def create_widgets(self):
        # Role selection
        self.role_var = tk.StringVar(value="doctor")
        
        # Labels
        tk.Label(self.root, text="Username:").grid(row=0, column=0, padx=10, pady=5)
        tk.Label(self.root, text="Password:").grid(row=1, column=0, padx=10, pady=5)
        tk.Label(self.root, text="Role:").grid(row=2, column=0, padx=10, pady=5)

        # Entries
        self.username_entry = tk.Entry(self.root)
        self.password_entry = tk.Entry(self.root, show="*")
        
        # Role dropdown
        self.role_dropdown = tk.OptionMenu(self.root, self.role_var, "doctor", "nurse")

        # Grid layout
        self.username_entry.grid(row=0, column=1, padx=10, pady=5)
        self.password_entry.grid(row=1, column=1, padx=10, pady=5)
        self.role_dropdown.grid(row=2, column=1, padx=10, pady=5, sticky="ew")

        # Login button
        tk.Button(self.root, text="Login", command=self.authenticate).grid(row=3, column=1, pady=10)

    def authenticate(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        role = self.role_var.get()

        try:
            query = """
                SELECT * FROM staff 
                WHERE username = %s 
                AND password = %s 
                AND role = %s
            """
            self.cursor.execute(query, (username, password, role))
            result = self.cursor.fetchone()

            if result:
                self.root.destroy()
                self.open_dashboard(role, username)
            else:
                messagebox.showerror("Error", "Invalid credentials or role mismatch")
                
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def open_dashboard(self, role, username):
        dashboard = tk.Tk()
        dashboard.title(f"Hospital Dashboard - {role.capitalize()}")
        dashboard.geometry("500x400")
        
        welcome_label = tk.Label(
            dashboard, 
            text=f"Welcome {role.capitalize()} {username}",
            font=("Arial", 14)
        )
        welcome_label.pack(pady=20)
        
        # Add role-specific components
        if role == "doctor":
            tk.Label(dashboard, text="Doctor Functions:").pack()
            tk.Button(dashboard, text="View Patient Records").pack(pady=5)
            tk.Button(dashboard, text="Write Prescriptions").pack(pady=5)
            
        elif role == "nurse":
            tk.Label(dashboard, text="Nurse Functions:").pack()
            tk.Button(dashboard, text="Record Vital Signs").pack(pady=5)
            tk.Button(dashboard, text="Medication Administration").pack(pady=5)

        dashboard.mainloop()

    def __del__(self):
        if self.connection.is_connected():
            self.cursor.close()
            self.connection.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalLogin(root)
    root.mainloop()