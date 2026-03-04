import tkinter as tk
from tkinter import messagebox
import mysql.connector

# Function to add patient to the database
def add_patient():
    fname = name_entry.get()
    lname = lname_entry.get()
    age = age_entry.get()
    gender = gender_var.get()
    phone = phone_entry.get()
    address = address_entry.get()

    if not fname or not lname or not age or not gender or not phone or not address:
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
        # Connect to the database
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="HMS"
        )
        cursor = conn.cursor()

        # Insert patient data into the database
        query = "INSERT INTO patients (first_name, last_name, age, contact_number, gender, address) VALUES (%s, %s, %s, %s, %s, %s)"
        cursor.execute(query, (fname, lname, age, phone, gender, address))
        conn.commit()

        messagebox.showinfo("Success", "Patient added successfully!")
        name_entry.delete(0, tk.END)
        lname_entry.delete(0, tk.END)
        age_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        address_entry.delete(0, tk.END)
        gender_var.set("")

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

# GUI setup
root = tk.Tk()
root.title("Hospital Management System - Add Patient")
root.configure(bg="#f0f8ff")  # Light blue background

# Styling variables
label_bg = "#f0f8ff"
label_fg = "#000080"  # Navy blue
entry_bg = "#ffffff"
entry_fg = "#000000"
button_bg = "#4682b4"  # Steel blue
button_fg = "#ffffff"

# Labels and entries
tk.Label(root, text="Add a Patient", bg=label_bg, fg=label_fg, font=("Helvetica", 16, "bold")).grid(row=0, column=0, columnspan=2, padx=10, pady=10)


tk.Label(root, text="First Name:", bg=label_bg, fg=label_fg).grid(row=2, column=0, padx=10, pady=5)
name_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
name_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(root, text="Last Name:", bg=label_bg, fg=label_fg).grid(row=3, column=0, padx=10, pady=5)
lname_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
lname_entry.grid(row=3, column=1, padx=10, pady=5)

tk.Label(root, text="Age:", bg=label_bg, fg=label_fg).grid(row=4, column=0, padx=10, pady=5)
age_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
age_entry.grid(row=4, column=1, padx=10, pady=5)

tk.Label(root, text="Gender:", bg=label_bg, fg=label_fg).grid(row=5, column=0, padx=10, pady=5)
gender_var = tk.StringVar()
tk.Radiobutton(root, text="Male", variable=gender_var, value="Male", bg=label_bg, fg=label_fg).grid(row=5, column=1, sticky="w")
tk.Radiobutton(root, text="Female", variable=gender_var, value="Female", bg=label_bg, fg=label_fg).grid(row=5, column=2, sticky="w")

tk.Label(root, text="Phone Number:", bg=label_bg, fg=label_fg).grid(row=6, column=0, padx=10, pady=5)
phone_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
phone_entry.grid(row=6, column=1, padx=10, pady=5)

tk.Label(root, text="Address:", bg=label_bg, fg=label_fg).grid(row=7, column=0, padx=10, pady=5)
address_entry = tk.Entry(root, bg=entry_bg, fg=entry_fg)
address_entry.grid(row=7, column=1, padx=10, pady=5)

# Add Patient button
tk.Button(root, text="Add Patient", command=add_patient, bg=button_bg, fg=button_fg).grid(row=8, column=0, columnspan=3, pady=10)

root.mainloop()