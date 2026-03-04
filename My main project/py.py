import mysql.connector
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="pms"
)
cursor = db.cursor()

# Global variables for widgets
root = None
tab_control = None
entry_name = entry_quantity = entry_exp_date = entry_price = None
tree_inventory = None
sale_name = sale_quantity = None
sales_output = None
pres_name = pres_patient = pres_medicines = None
pres_output = None

def create_inventory_tab():
    global entry_name, entry_quantity, entry_exp_date, entry_price, tree_inventory

    frame = ttk.Frame(tab_control)
    tab_control.add(frame, text="Inventory")

    ttk.Label(frame, text="Add New Medicine", font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

    ttk.Label(frame, text="Medicine Name").grid(row=1, column=0, padx=5, pady=5, sticky='W')
    ttk.Label(frame, text="Quantity").grid(row=2, column=0, padx=5, pady=5, sticky='W')
    ttk.Label(frame, text="Expiration Date (YYYY-MM-DD)").grid(row=3, column=0, padx=5, pady=5, sticky='W')
    ttk.Label(frame, text="Price(GHS)").grid(row=4, column=0, padx=5, pady=5, sticky='W')

    entry_name = ttk.Entry(frame)
    entry_quantity = ttk.Entry(frame)
    entry_exp_date = ttk.Entry(frame)
    entry_price = ttk.Entry(frame)

    entry_name.grid(row=1, column=1, padx=5, pady=5)
    entry_quantity.grid(row=2, column=1, padx=5, pady=5)
    entry_exp_date.grid(row=3, column=1, padx=5, pady=5)
    entry_price.grid(row=4, column=1, padx=5, pady=5)

    ttk.Button(frame, text="Add Medicine", command=add_medicine).grid(row=5, column=1, pady=10)

    tree_inventory = ttk.Treeview(frame, columns=('ID', 'Name', 'Qty', 'Expiry', 'Price'), show='headings')
    tree_inventory.column("ID", width=30, anchor='center')
    tree_inventory.column("Name", width=150)
    tree_inventory.column("Qty", width=50, anchor='center')
    tree_inventory.column("Expiry", width=100)
    tree_inventory.column("Price", width=70)

    for col in tree_inventory['columns']:
        tree_inventory.heading(col, text=col)

    tree_inventory.grid(row=6, column=0, columnspan=2, padx=10, pady=10, sticky='nsew')
    frame.grid_rowconfigure(6, weight=1)
    frame.grid_columnconfigure(1, weight=1)

    load_inventory()

def add_medicine():
    name = entry_name.get()
    quantity = entry_quantity.get()
    exp_date = entry_exp_date.get()
    price = entry_price.get()

    if not name or not quantity or not exp_date or not price:
        messagebox.showwarning("Input Error", "All fields are required.")
        return

    try:
        datetime.strptime(exp_date, "%Y-%m-%d")
        sql = "INSERT INTO inventory (name, quantity, expiration_date, price) VALUES (%s, %s, %s, %s)"
        val = (name, int(quantity), exp_date, float(price))
        cursor.execute(sql, val)
        db.commit()
        load_inventory()
        messagebox.showinfo("Success", "Medicine added successfully.")
    except ValueError:
        messagebox.showerror("Date Error", "Enter date in YYYY-MM-DD format.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def load_inventory():
    for row in tree_inventory.get_children():
        tree_inventory.delete(row)

    cursor.execute("SELECT * FROM inventory")
    for row in cursor.fetchall():
        tree_inventory.insert('', tk.END, values=row)

def create_sales_tab():
    global sale_name, sale_quantity, sales_output

    frame = ttk.Frame(tab_control)
    tab_control.add(frame, text="Sales")

    ttk.Label(frame, text="New Sale", font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

    ttk.Label(frame, text="Medicine Name").grid(row=1, column=0, padx=5, pady=5, sticky='W')
    ttk.Label(frame, text="Quantity").grid(row=2, column=0, padx=5, pady=5, sticky='W')

    sale_name = ttk.Entry(frame)
    sale_quantity = ttk.Entry(frame)

    sale_name.grid(row=1, column=1, padx=5, pady=5)
    sale_quantity.grid(row=2, column=1, padx=5, pady=5)

    ttk.Button(frame, text="Process Sale", command=process_sale).grid(row=3, column=1, pady=10)

    sales_output = tk.Text(frame, height=10, width=50)
    sales_output.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

def process_sale():
    name = sale_name.get()
    quantity = sale_quantity.get()

    if not name or not quantity:
        messagebox.showwarning("Input Error", "All fields are required.")
        return

    try:
        quantity = int(quantity)
        cursor.execute("SELECT quantity, price FROM inventory WHERE name=%s", (name,))
        item = cursor.fetchone()

        if item:
            stock_qty, price = item
            if quantity > stock_qty:
                messagebox.showwarning("Stock Error", "Not enough stock.")
            else:
                total = quantity * price
                cursor.execute("UPDATE inventory SET quantity = quantity - %s WHERE name = %s", (quantity, name))
                cursor.execute("INSERT INTO sales (medicine_name, quantity, total_price, sale_time) VALUES (%s, %s, %s, %s)",
                               (name, quantity, total, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
                db.commit()
                load_inventory()
                sales_output.insert(tk.END, f"Sold {quantity} x {name} = ${total:.2f}\n")
        else:
            messagebox.showerror("Not Found", "Medicine not found in inventory.")
    except ValueError:
        messagebox.showerror("Input Error", "Quantity must be a number.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def create_prescription_tab():
    global pres_name, pres_patient, pres_medicines, pres_output

    frame = ttk.Frame(tab_control)
    tab_control.add(frame, text="Prescriptions")

    ttk.Label(frame, text="New Prescription", font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

    ttk.Label(frame, text="Prescription Name").grid(row=1, column=0, padx=5, pady=5, sticky='W')
    ttk.Label(frame, text="Patient Name").grid(row=2, column=0, padx=5, pady=5, sticky='W')
    ttk.Label(frame, text="Medicines (Format: name1:qty1, name2:qty2)").grid(row=3, column=0, padx=5, pady=5, sticky='W')

    pres_name = ttk.Entry(frame)
    pres_patient = ttk.Entry(frame)
    pres_medicines = ttk.Entry(frame, width=50)

    pres_name.grid(row=1, column=1, padx=5, pady=5)
    pres_patient.grid(row=2, column=1, padx=5, pady=5)
    pres_medicines.grid(row=3, column=1, padx=5, pady=5)

    ttk.Button(frame, text="Submit Prescription", command=submit_prescription).grid(row=4, column=1, pady=10)

    pres_output = tk.Text(frame, height=10, width=60)
    pres_output.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

def submit_prescription():
    name = pres_name.get()
    patient = pres_patient.get()
    meds_input = pres_medicines.get()

    if not name or not patient or not meds_input:
        messagebox.showwarning("Input Error", "All fields are required.")
        return

    try:
        meds_list = [item.strip() for item in meds_input.split(',')]
        parsed_meds = []
        for med in meds_list:
            med_name, qty = med.split(':')
            parsed_meds.append((med_name.strip(), int(qty.strip())))

        for med_name, qty in parsed_meds:
            cursor.execute("SELECT quantity FROM inventory WHERE name=%s", (med_name,))
            result = cursor.fetchone()
            if not result or result[0] < qty:
                raise Exception(f"Not enough stock for '{med_name}'.")

        for med_name, qty in parsed_meds:
            cursor.execute("UPDATE inventory SET quantity = quantity - %s WHERE name=%s", (qty, med_name))

        cursor.execute('''
            INSERT INTO prescriptions (prescription_name, patient_name, medicines, created_at)
            VALUES (%s, %s, %s, %s)
        ''', (name, patient, meds_input, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        db.commit()

        load_inventory()
        pres_output.insert(tk.END, f"Prescription '{name}' for {patient} submitted.\n")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def main():
    global root, tab_control

    root = tk.Tk()
    root.title("Pharmacy Management System")
    root.geometry("800x600")

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TLabel", font=('Arial', 10))
    style.configure("TButton", font=('Arial', 10))
    style.configure("Treeview.Heading", font=('Arial', 10, 'bold'))

    tab_control = ttk.Notebook(root)
    tab_control.pack(expand=1, fill='both')

    create_inventory_tab()
    create_sales_tab()
    create_prescription_tab()

    root.mainloop()


main()
