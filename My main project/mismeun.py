import tkinter as tk
from tkinter import ttk

# Create the main application window
root = tk.Tk()
root.title("Hospital Management System")
root.geometry("600x400")

# Function to show a specific frame
def show_frame(frame):
    frame.tkraise()

# Create the main menu frame
main_menu_frame = tk.Frame(root, bg="lightblue", padx=10, pady=10)
main_menu_frame.grid(row=0, column=0, sticky="nsew")

# Create individual frames for each section
stuff_frame = tk.Frame(root, bg="white", padx=10, pady=10)
patient_record_frame = tk.Frame(root, bg="white", padx=10, pady=10)
appointment_frame = tk.Frame(root, bg="white", padx=10, pady=10)
pharmacy_frame = tk.Frame(root, bg="white", padx=10, pady=10)
billing_frame = tk.Frame(root, bg="white", padx=10, pady=10)

for frame in (main_menu_frame, stuff_frame, patient_record_frame, appointment_frame, pharmacy_frame, billing_frame):
    frame.grid(row=0, column=0, sticky="nsew")

# Add a title label to the main menu
title_label = tk.Label(main_menu_frame, text="Hospital Management System", font=("Arial", 16, "bold"), bg="lightblue")
title_label.grid(row=0, column=0, columnspan=2, pady=10)

# Add buttons for each menu item in a "box box" layout
def create_menu_button(frame, text, command, row, col):
    button = ttk.Button(frame, text=text, command=command)
    button.grid(row=row, column=col, padx=10, pady=5, sticky="ew")

create_menu_button(main_menu_frame, "Stuff", lambda: show_frame(stuff_frame), 1, 0)
create_menu_button(main_menu_frame, "Patient Record", lambda: show_frame(patient_record_frame), 1, 1)
create_menu_button(main_menu_frame, "Appointment", lambda: show_frame(appointment_frame), 2, 0)
create_menu_button(main_menu_frame, "Pharmacy", lambda: show_frame(pharmacy_frame), 2, 1)
create_menu_button(main_menu_frame, "Billing", lambda: show_frame(billing_frame), 3, 0)

# Add a "Back to Main Menu" button to each section frame
def add_back_button(frame):
    back_button = ttk.Button(frame, text="Back to Main Menu", command=lambda: show_frame(main_menu_frame))
    back_button.pack(pady=20)

# Populate each section frame
def populate_section_frame(frame, text):
    label = tk.Label(frame, text=text, font=("Arial", 14), bg="white")
    label.pack(pady=10)
    add_back_button(frame)

populate_section_frame(stuff_frame, "Stuff Section")
populate_section_frame(patient_record_frame, "Patient Record Section")
populate_section_frame(appointment_frame, "Appointment Section")
populate_section_frame(pharmacy_frame, "Pharmacy Section")
populate_section_frame(billing_frame, "Billing Section")

# Show the main menu initially
show_frame(main_menu_frame)

# Run the application
root.mainloop()