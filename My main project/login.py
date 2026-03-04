import tkinter as tk
from tkinter import messagebox
import mysql.connector

# Database setup (ensure the database and table exist)


def authenticate():
    username = username_entry.get()
    password = password_entry.get()
    role = role_var.get()

    conn = mysql.connector.connect(
        host="localhost",
        user="root",  # Replace with your MySQL username
        password="",  # Replace with your MySQL password
        database="HMS"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT password, role FROM users WHERE staff_id = %s AND password = %s", (username, password))
    result = cursor.fetchone()
    conn.close()

    if result:
         root.destroy()  # Close login window
         open_dashboard(role, username)
        
        # if result[0] == password and result[1] == role:
        #     root.destroy()  # Close login window
        #     open_dashboard(role, username)
        # else:
        #     messagebox.showerror("Error", "Invalid credentials or role mismatch")
    else:
        messagebox.showerror("Error", "User not found")

def open_dashboard(role, username):
    dashboard = tk.Tk()
    dashboard.title(f"Hospital Dashboard - {role.capitalize()}")
    dashboard.geometry("800x800")
    dashboard.configure(bg="#e6f7ff")  # Light cyan background

    welcome_label = tk.Label(
        dashboard,
        text=f"Welcome {role.capitalize()} {username}",
        font=("Arial", 14, "bold"),
        bg="#e6f7ff",
        fg="#000080",
    )
    welcome_label.pack(pady=20)

    # Add role-specific functionality here
    if role == "doctor":
        tk.Label(
            dashboard,
            text="Patient Records | Appointments | Prescriptions",
            bg="#e6f7ff",
            fg="#000080",
            font=("Arial", 12),
        ).pack()
    elif role == "nurse":
        tk.Label(
            dashboard,
            text="Patient Monitoring | Vital Signs | Medication Administration",
            bg="#e6f7ff",
            fg="#000080",
            font=("Arial", 12),
        ).pack()

    dashboard.mainloop()




# Initialize main window
root = tk.Tk()
root.title("Hospital Staff Login")
root.geometry("800x800")
root.configure(bg="#f0f8ff")  # Light blue background

# Fonts
label_font = ("Arial", 12, "bold")
entry_font = ("Arial", 11)
button_font = ("Arial", 11, "bold")

# Role selection
role_var = tk.StringVar(value="doctor")

# Labels
#tk.Label(root, text="🏥 Hospital Connect", bg="#f0f8ff", fg="#000080", font=("Arial", 16, "bold")).grid(row=0, column=0, padx=10, pady=10, sticky="w")
tk.Label(root, text="🏥 Welcome to Hospital Connect", bg="#f0f2f5", font=("Arial", 20, "bold")).grid(row=0, column=1, padx=20, pady=20, sticky="news",)
tk.Label(root, text="User ID:", bg="#f0f8ff", fg="#000080", font=label_font).grid(row=1, column=0, padx=10, pady=10, sticky="w")
tk.Label(root, text="Password:", bg="#f0f8ff", fg="#000080", font=label_font).grid(row=2, column=0, padx=10, pady=10, sticky="w")
tk.Label(root, text="Role:", bg="#f0f8ff", fg="#000080", font=label_font).grid(row=3, column=0, padx=10, pady=10, sticky="w")

# Entries
username_entry = tk.Entry(root, font=entry_font)
password_entry = tk.Entry(root, show="*", font=entry_font)

# Role dropdown
role_dropdown = tk.OptionMenu(root, role_var, "doctor", "nurse","MIS")
role_dropdown.configure(bg="#add8e6", fg="#000080", font=entry_font)  # Light blue dropdown

# Grid layout
username_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
password_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")
role_dropdown.grid(row=3, column=1, padx=10, pady=10, sticky="ew")

# Login button
tk.Button(root, text="Login", command=authenticate, bg="#4682b4", fg="white", font=button_font).grid(row=4, column=1, pady=20, sticky="ew")

root.mainloop()