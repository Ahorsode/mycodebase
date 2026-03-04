import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

class HospitalLogin:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("800x1000")
        self.selected_role = None  # To store the selected role
        self.setup_database()  # Initialize the database
        self.setup_ui()
        
    def setup_database(self):
        # Connect to MySQL database (using XAMPP)
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",  # Default XAMPP username
                password="",  # Default XAMPP password
                database="HMS"
            )
            self.cursor = self.conn.cursor()

            self.conn.commit()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
            self.root.destroy()

    def setup_ui(self):
        # Main container
        main_frame = tk.Frame(self.root, bg="#f0f2f5")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header Section
        header_frame = tk.Frame(main_frame, bg="#f0f2f5")
        header_frame.pack(pady=40)
        
        tk.Label(header_frame, 
                text="🏥 Hospital Connect", 
                font=("Arial", 24, "bold"), 
                bg="#f0f2f5").pack()
                
        tk.Label(header_frame, 
                text="Manage patient care and medical services efficiently", 
                font=("Arial", 12), 
                bg="#f0f2f5").pack(pady=10)
        
        # Login Form
        form_frame = tk.Frame(main_frame, bg="white", padx=20, pady=20)
        form_frame.pack(padx=30, pady=10, fill=tk.BOTH)
        
        # Select Role (Doctor or Nurse) using a dropdown
        tk.Label(form_frame, text="Select Role", 
                anchor="w", bg="white").pack(fill=tk.X, pady=(10, 0))
        
        self.role_combobox = ttk.Combobox(form_frame, state="readonly", 
                                          values=["Doctor", "Nurse"])
        self.role_combobox.pack(fill=tk.X, pady=5)
        self.role_combobox.bind("<<ComboboxSelected>>", self.select_role)
        
        # Username/Email Field
        tk.Label(form_frame, text="Staff ID ", 
                anchor="w", bg="white").pack(fill=tk.X, pady=(20, 0))
        self.username_entry = ttk.Entry(form_frame)
        self.username_entry.pack(fill=tk.X, pady=5)
        
        # Password Field
        tk.Label(form_frame, text="Password", 
                anchor="w", bg="white").pack(fill=tk.X, pady=(10, 0))
        self.password_entry = ttk.Entry(form_frame, show="•")
        self.password_entry.pack(fill=tk.X, pady=5)
        
        # Login Button
        login_btn = tk.Button(form_frame, text="Log In", bg="#1877f2", fg="white",
                            relief="flat", font=("Arial", 12, "bold"),
                            command=self.attempt_login)
        login_btn.pack(fill=tk.X, pady=10)
        
        # Forgot Password
        tk.Button(form_frame, text="Forgot Password?", 
                 border=0, bg="white", fg="#1877f2",
                 command=self.forgot_password).pack(pady=10)
        
        # Separator
        ttk.Separator(form_frame).pack(fill=tk.X, pady=10)
        
        # Patient Registration Section
        bottom_frame = tk.Frame(main_frame, bg="#f0f2f5")
        bottom_frame.pack(pady=20)
        tk.Button(bottom_frame, text="Create Patient Profile", 
                  border=0, bg="#f0f2f5", fg="#1c1e21",
                  command=self.create_patient_profile).pack()

    def attempt_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not self.selected_role:
            messagebox.showerror("Error", "Please select a role before logging in")
            return
        
        if username and password:
            # Query the database to check credentials
            self.cursor.execute("""
                SELECT * FROM users WHERE role = %s AND staff_id = %s AND password = %s
            """, (self.selected_role, username, password))
            user = self.cursor.fetchone()
            
            if user:
                messagebox.showinfo("Login Successful", 
                                    f"Welcome, {username}!\nRole: {self.selected_role}")
            else:
                messagebox.showerror("Login Failed", 
                                     "Invalid credentials. Please try again.")
        else:
            messagebox.showerror("Error", "Please fill in all fields")

    def forgot_password(self):
        messagebox.showinfo("Password Recovery", 
                           "Password reset link sent to registered email\n"
                           "(Implement actual password reset logic)")

    def select_role(self, event):
        self.selected_role = self.role_combobox.get()
        messagebox.showinfo("Role Selection", 
                           f"You selected: {self.selected_role}")

    def create_patient_profile(self):
        messagebox.showinfo("New Patient", 
                           "Opening patient registration form\n"
                           "(Implement patient registration system)")

    def __del__(self):
        # Close the database connection when the app is closed
        if hasattr(self, 'conn') and self.conn.is_connected():
            self.conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalLogin(root)
    root.mainloop()
