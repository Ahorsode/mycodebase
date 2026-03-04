import tkinter as tk
from tkinter import messagebox
import mysql.connector

# Function to add patient to the database
def add_patient():
    fname = name_entry.get()
    lname = lname_entry.get()
    department_id = department_id_entry.get()
    gender = gender_var.get()
    specialization = specialization_entry.get()
    phone = phone_entry.get()
    email = address_entry.get()

    if not fname or not lname or not department_id or not gender or not phone or not specialization or not email:
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
       
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="HMS"
        )
        cursor = conn.cursor()

        
        query = "INSERT INTO doctors (first_name, last_name, gender,specialization, contact_number, department_id, email) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        cursor.execute(query, (fname, lname, gender,specialization, phone, department_id, email))
        conn.commit()

        messagebox.showinfo("Success", "Patient added successfully!")
        name_entry.delete(0, tk.END)
        lname_entry.delete(0, tk.END)
        department_id_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        address_entry.delete(0, tk.END)
        specialization_entry.delete(0, tk.END)
        gender_var.set("")

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


root = tk.Tk()
root.title("Hospital Management System - Add Patient")
root.configure(bg="#f0f8ff")  


label_bg = "#f0f8ff"
label_fg = "#000080"  # Navy blue
entry_bg = "#ffffff"
entry_fg = "#000000"
button_bg = "#4682b4"  # Steel blue
button_fg = "#ffffff"

# Labels and entries
tk.Label(root, text="Add a New Doctor", bg=label_bg, fg=label_fg, font=("Helvetica", 16, "bold")).grid(row=0, column=0, columnspan=3, padx=10, pady=10)

tk.Label(root, text="First Name:", bg=label_bg, fg=label_fg).grid(row=3, column=0, padx=10, pady=5)
name_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
name_entry.grid(row=3, column=1, padx=10, pady=5)

tk.Label(root, text="Last Name:", bg=label_bg, fg=label_fg).grid(row=4, column=0, padx=10, pady=5)
lname_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
lname_entry.grid(row=4, column=1, padx=10, pady=5)

tk.Label(root, text="Department ID :", bg=label_bg, fg=label_fg).grid(row=5, column=0, padx=10, pady=5)
department_id_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
department_id_entry.grid(row=5, column=1, padx=10, pady=5)

tk.Label(root, text="Gender:", bg=label_bg, fg=label_fg).grid(row=6, column=0, padx=10, pady=5)
gender_var = tk.StringVar()
tk.Radiobutton(root, text="Male", variable=gender_var, value="Male", bg=label_bg, fg=label_fg).grid(row=6, column=1, sticky="w")
tk.Radiobutton(root, text="Female", variable=gender_var, value="Female", bg=label_bg, fg=label_fg).grid(row=6, column=2, sticky="w")

tk.Label(root, text="Specialization:", bg=label_bg, fg=label_fg).grid(row=7, column=0, padx=10, pady=5)
specialization_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
specialization_entry.grid(row=7, column=1, padx=10, pady=5)

tk.Label(root, text="Phone Number:", bg=label_bg, fg=label_fg).grid(row=8, column=0, padx=10, pady=5)
phone_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
phone_entry.grid(row=8, column=1, padx=10, pady=5)

tk.Label(root, text="Email:", bg=label_bg, fg=label_fg).grid(row=9, column=0, padx=10, pady=5)
address_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
address_entry.grid(row=9, column=1, padx=10, pady=5)

# Add Patient button
tk.Button(root, text="Add Doctor", command=add_patient, bg=button_bg, fg=button_fg).grid(row=10, column=0, columnspan=3, pady=10)

root.mainloop()