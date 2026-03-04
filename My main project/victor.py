from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import tkinter
import random 
import mysql.connector  # Required for database connection

import csv
from datetime import datetime
import numpy as np   
style = ttk.Style()

# this is the place i conneted the database function
def connectDB():
    try:
        return mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='stock_management33'
        )
    except Exception as e:
        messagebox.showerror("Error", f"Database Connection Error: {str(e)}")
        return None

# Add these imports at the top
# Removed unused import
# Removed unused import

def showLoginWindow():
    root = tkinter.Tk()
    root.withdraw()
    
    login_window = tkinter.Toplevel()
    login_window.title("Login - Stock Management System")
    login_window.geometry("300x300")  
    
    

    username_var = tkinter.StringVar()
    password_var = tkinter.StringVar()
    
    def login():
        username = username_var.get()
        password = password_var.get()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return

        try:
            conn = connectDB()
            if conn:
                cursor = conn.cursor()
                sql = "SELECT * FROM users WHERE username=%s AND password=%s"
                cursor.execute(sql, (username, password))
                result = cursor.fetchone()
                conn.close()

                if result:
                    login_window.destroy()
                    root.destroy()
                    showMainApp()
                else:
                    messagebox.showerror("Error", "Invalid username or password")
        except Exception as e:
            messagebox.showerror("Error", f"Login Error: {str(e)}")

    Label(login_window, text="Username").pack(pady=10)
    Entry(login_window, textvariable=username_var).pack()

    Label(login_window, text="Password").pack(pady=10)
    Entry(login_window, textvariable=password_var, show="*").pack()

    Button(login_window, text="Login", command=login, bg="#196E78", fg="white").pack(pady=20)

    login_window.mainloop()

def showMainApp():
    global window, my_tree, placeholderArray, saveBtn, updateBtn, deleteBtn, selectBtn, findBtn, clearBtn, exportBtn, generateIdBtn, dateCombo

    window = tkinter.Tk()
    window.title("Stock Management System")
    window.geometry("720x640")

    # I did Initialize placeholder array
    placeholderArray = []
    for _ in range(6):
        var = tkinter.StringVar()
        var.set('')  
        placeholderArray.append(var)

    # Move all UI creation code here
    my_tree = ttk.Treeview(window, show='headings', height=20)
    frame = tkinter.Frame(window, bg="#02477A")
    frame.pack()
    
    btnColor="#196E78"

    manageFram=tkinter.LabelFrame(frame,text="Manage",borderwidth=5)
    manageFram.grid(row=0,column=0,sticky="W",padx=[20,200],pady=20,ipadx=[6])

    saveBtn = Button(manageFram, text="SAVE", width=10, borderwidth=3, bg=btnColor, fg='white')
    updateBtn = Button(manageFram, text="UPDATE", width=10, borderwidth=3, bg=btnColor, fg='white')
    deleteBtn = Button(manageFram, text="DELETE", width=10, borderwidth=3, bg=btnColor, fg='white')
    selectBtn = Button(manageFram, text="SELECT", width=10, borderwidth=3, bg=btnColor, fg='white')
    findBtn = Button(manageFram, text="FIND", width=10, borderwidth=3, bg=btnColor, fg='white')
    clearBtn = Button(manageFram, text="CLEAR", width=10, borderwidth=3, bg=btnColor, fg='white')
    exportBtn = Button(manageFram, text="EXPORT EXCEL", width=15, borderwidth=3, bg=btnColor, fg='white')

    saveBtn.grid(row=0,column=0,padx=5,pady=5)
    updateBtn.grid(row=0,column=1,padx=5,pady=5)
    deleteBtn.grid(row=0,column=2,padx=5,pady=5)
    selectBtn.grid(row=0,column=3,padx=5,pady=5)
    findBtn.grid(row=0,column=4,padx=5,pady=5)
    clearBtn.grid(row=0,column=5,padx=5,pady=5)
    exportBtn.grid(row=0,column=6,padx=5,pady=5)

    entriesFram=tkinter.LabelFrame(frame,text="From",borderwidth=5)
    entriesFram.grid(row=1,column=0,sticky="W",padx=[10,200],pady=[0,20],ipadx=[6])

    categroryArray=['Networking Tools','Computer Parts','Repair Tools','Gadgets']

    itemIdLabel=Label(entriesFram,text="ITEM ID",anchor="e",width=10)
    nameLabel=Label(entriesFram,text="NAME",anchor="e",width=10)
    priceLabel=Label(entriesFram,text="PRICE",anchor="e",width=10)
    qntLabel=Label(entriesFram,text="QNT",anchor="e",width=10)
    categroyLabel=Label(entriesFram,text="CATEGRORY",anchor="e",width=10)
    dateLabel=Label(entriesFram,text="DATE",anchor="e",width=10)

    itemIdLabel.grid(row=0,column=0,padx=5,pady=5)
    nameLabel.grid(row=1,column=0,padx=5,pady=5)
    priceLabel.grid(row=2,column=0,padx=5,pady=5)
    qntLabel.grid(row=3,column=0,padx=5,pady=5)
    dateLabel.grid(row=4,column=0,padx=5,pady=5) 
    categroyLabel.grid(row=5,column=0,padx=5,pady=5)  

    itemIdCombo=ttk.Combobox(entriesFram,width=47,textvariable=placeholderArray[0])
    nameCombo=ttk.Combobox(entriesFram,width=47,textvariable=placeholderArray[1])
    priceCombo=ttk.Combobox(entriesFram,width=47,textvariable=placeholderArray[2])
    qntCombo=ttk.Combobox(entriesFram,width=47,textvariable=placeholderArray[3])
    categroyCombo=ttk.Combobox(entriesFram,width=47,textvariable=placeholderArray[4],value=categroryArray)
    dateCombo=ttk.Combobox(entriesFram,width=47,textvariable=placeholderArray[5])

    itemIdCombo.grid(row=0,column=1,padx=5,pady=5)
    nameCombo.grid(row=1,column=1,padx=5,pady=5)
    priceCombo.grid(row=2,column=1,padx=5,pady=5)
    qntCombo.grid(row=3,column=1,padx=5,pady=5)
    dateCombo.grid(row=4,column=1,padx=5,pady=5)     
    categroyCombo.grid(row=5,column=1,padx=5,pady=5)  

    generateIdBtn=Button(entriesFram,text="GENERATE ID",borderwidth=3)
    generateIdBtn.grid(row=0,column=2,padx=5,pady=5)

    # I add button configurations here to make it simple
    saveBtn.config(command=saveItem)
    updateBtn.config(command=updateItem)
    selectBtn.config(command=selectItem)
    deleteBtn.config(command=deleteItem)
    findBtn.config(command=findItem)
    clearBtn.config(command=clearFields)
    exportBtn.config(command=exportToExcel)
    generateIdBtn.config(command=generateId)

   
    setCurrentDate()
    dateCombo.config(state='normal')  

    style.configure(window)
    my_tree['columns']=("Item Id","Name","Price","Quantity","Date","Category")
    my_tree.column("#0",width=0,stretch=NO)
    my_tree.column("Item Id",anchor=W,width=70)
    my_tree.column("Name",anchor=W,width=125)
    my_tree.column("Price",anchor=W,width=125)
    my_tree.column("Quantity",anchor=W,width=100)
    my_tree.column("Date",anchor=W,width=150)
    my_tree.column("Category",anchor=W,width=150)
    my_tree.heading("Item Id",text="Item Id",anchor=W)
    my_tree.heading("Name",text="Name",anchor=W)
    my_tree.heading("Price",text="Price",anchor=W)
    my_tree.heading("Quantity",text="Quantity",anchor=W)
    my_tree.heading("Date",text="Date",anchor=W)
    my_tree.heading("Category",text="Category",anchor=W)

    my_tree.tag_configure('orow',background="#EEEEEE")
    my_tree.pack()

    # Move refreshTable outside the local scope
    global refreshTable
    def refreshTable():
        # Clear existing items
        for data in my_tree.get_children():
            my_tree.delete(data)
        
        try:
            conn = connectDB()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM items")
                rows = cursor.fetchall()
                
                # Insert all rows into the treeview
                for row in rows:
                    my_tree.insert('', END, values=row, tags='orow')
                
                conn.close()
                
                # Debug message for empty table
                if not rows:
                    print("No items found in database")
        except Exception as e:
            print(f"Debug - Refresh Error: {str(e)}")
            messagebox.showerror("Error", f"Table Refresh Error: {str(e)}")

    # Call refreshTable after everything is set up
    window.after(100, refreshTable)  
    
    window.resizable(False,False)
    window.mainloop()

def selectItem():
    selected = my_tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Please select an item from the table")
        return
    
    item = my_tree.item(selected[0])['values']
    for i in range(len(placeholderArray)):
        placeholderArray[i].set(item[i])

def exportToExcel():
    try:
        with open('stock_report.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Item Id", "Name", "Price", "Quantity", "Date", "Category"])
            for item in my_tree.get_children():
                writer.writerow(my_tree.item(item)['values'])
        messagebox.showinfo("Success", "Data exported successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Export Error: {str(e)}")

def deleteItem():
    if not placeholderArray[0].get():
        messagebox.showwarning("Warning", "Please select an item first")
        return
    
    if messagebox.askyesno("Confirm", "Are you sure you want to delete this item?"):
        try:
            conn = connectDB()
            if conn:
                cursor = conn.cursor()
                sql = "DELETE FROM items WHERE item_id=%s"
                cursor.execute(sql, (placeholderArray[0].get(),))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Item deleted successfully!")
                clearFields()
                refreshTable()
        except Exception as e:
            messagebox.showerror("Error", f"Delete Error: {str(e)}")

def findItem():
    search_term = placeholderArray[0].get() or placeholderArray[1].get()
    if not search_term:
        # If no search term, refresh to show all items
        refreshTable()
        return
    
    for item in my_tree.get_children():
        my_tree.delete(item)
    
    try:
        conn = connectDB()
        if conn:
            cursor = conn.cursor()
            sql = """SELECT * FROM items WHERE item_id LIKE %s OR name LIKE %s"""
            cursor.execute(sql, (f"%{search_term}%", f"%{search_term}%"))
            rows = cursor.fetchall()
            
            if not rows:
                messagebox.showinfo("Info", "No matching items found")
                refreshTable()  # Show all items if no matches found
                return
                
            for row in rows:
                my_tree.insert(parent='', index='end', iid=str(row[0]), 
                             text="", values=row, tags="orow")
            conn.close()
    except Exception as e:
        messagebox.showerror("Error", f"Search Error: {str(e)}")

def setCurrentDate():
    current_date = datetime.now().strftime('%Y-%m-%d')
    placeholderArray[5].set(current_date)
    
    # Add date validation to the date field
    def validate_date():
        try:
            date_str = placeholderArray[5].get()
            if date_str:
                datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Error", "Invalid date format. Use YYYY-MM-DD")
            placeholderArray[5].set(current_date)
    
    dateCombo.bind('<FocusOut>', validate_date)

def clearFields():
    for i in range(len(placeholderArray)):
        placeholderArray[i].set('')

def generateId():
    id = f"ITEM{random.randint(10000,99999)}"
    placeholderArray[0].set(id)

def saveItem():
    # Get all values and strip whitespace
    values = []
    for i, p in enumerate(placeholderArray):
        val = p.get().strip() if p.get() is not None else ''
        values.append(val)
    
    # Check if any field is empty (except date which is auto-filled)
    if not values[0] or not values[1] or not values[2] or not values[3] or not values[4]:
        messagebox.showwarning("Warning", "Please fill all fields")
        return
    
    try:
        # Validate numeric fields
        float(values[2]) 
        int(values[3])    
        
        #  date is set
        if not values[5]:
            values[5] = datetime.now().strftime('%Y-%m-%d')
        
        conn = connectDB()
        if conn:
            cursor = conn.cursor()
        
            ordered_values = [
                values[0],  
                values[1], 
                values[2], 
                values[3],  
                values[5],  
                values[4]  
            ]
            
            sql = """INSERT INTO items (item_id, name, price, quantity, date, category ) 
                     VALUES (%s, %s, %s, %s, %s, %s)"""
            cursor.execute(sql, ordered_values)
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Item saved successfully!")
            clearFields()
            refreshTable()
    except ValueError:
        messagebox.showerror("Error", "Price must be a number and Quantity must be an integer")
    except Exception as e:
        messagebox.showerror("Error", f"Save Error: {str(e)}")

def updateItem():
    if not placeholderArray[0].get():
        messagebox.showwarning("Warning", "Please select an item first")
        return
    
    try:
        # Validate numeric fields
        float(placeholderArray[2].get())  # Price
        int(placeholderArray[3].get())    # Quantity
        
        conn = connectDB()
        if conn:
            cursor = conn.cursor()
            sql = """UPDATE items SET name=%s, price=%s, quantity=%s, date=%s, category=%s 
                     WHERE item_id=%s"""
            values = (
                placeholderArray[1].get(),  # name
                placeholderArray[2].get(),  # price
                placeholderArray[3].get(),  # quantity
                placeholderArray[5].get(),  # date
                placeholderArray[4].get(),  # category
                placeholderArray[0].get()   # item_id
            )
            cursor.execute(sql, values)
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Item updated successfully!")
            clearFields()
            refreshTable()
    except ValueError:
        messagebox.showerror("Error", "Price must be a number and Quantity must be an integer")
    except Exception as e:
        messagebox.showerror("Error", f"Update Error: {str(e)}")

def setupDatabase():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
        )
        cursor = conn.cursor()
        
        # Create database if not exists
        cursor.execute("CREATE DATABASE IF NOT EXISTS stock_management33")
        cursor.execute("USE stock_management33")
        
        # Create users table if it doesn't exist
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) NOT NULL,
                password VARCHAR(100) NOT NULL
            )
        """)
        
        # Create items table if it doesn't exist
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS items (
                item_id VARCHAR(20) PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                price DECIMAL(10,2) NOT NULL,
                quantity INT NOT NULL,
                date DATE NOT NULL,
                category VARCHAR(50) NOT NULL
            )
        """)
        
        # Check if admin user exists, only add if not present
        cursor.execute("SELECT * FROM users WHERE username='admin'")
        if not cursor.fetchone():
            cursor.execute("INSERT INTO users (username, password) VALUES ('admin', 'admin123')")
        
        # Add test items if the table is empty
        cursor.execute("SELECT COUNT(*) FROM items")
        if cursor.fetchone()[0] == 0:
            test_items = [
                ('ITEM10001', 'Ethernet Cable', 15.00, 20, '2025-04-07', 'Networking Tools'),
                ('ITEM10002', 'Hard Drive 1TB', 50.00, 10, '2025-04-07', 'Computer Parts'),
                ('ITEM10003', 'Screwdriver Set', 12.00, 25, '2025-04-07', 'Repair Tools'),
                ('ITEM10004', 'USB Hub', 8.50, 30, '2025-04-07', 'Gadgets'),
                ('ITEM10005', 'RAM 8GB DDR4', 35.00, 15, '2025-04-07', 'Computer Parts'),
                ('ITEM10006', 'Network Switch', 45.00, 12, '2025-04-07', 'Networking Tools'),
                ('ITEM10007', 'Thermal Paste', 5.99, 50, '2025-04-07', 'Computer Parts'),
                ('ITEM10008', 'Precision Pliers', 18.50, 15, '2025-04-07', 'Repair Tools'),
                ('ITEM10009', 'Wireless Mouse', 22.99, 25, '2025-04-07', 'Gadgets'),
                ('ITEM10010', 'Cat6 Cable 10m', 12.99, 40, '2025-04-07', 'Networking Tools'),
                ('ITEM10011', 'SSD 500GB', 75.00, 8, '2025-04-07', 'Computer Parts'),
                ('ITEM10012', 'Multimeter', 29.99, 10, '2025-04-07', 'Repair Tools'),
                ('ITEM10013', 'Bluetooth Speaker', 35.99, 18, '2025-04-07', 'Gadgets'),
                ('ITEM10014', 'Router', 89.99, 5, '2025-04-07', 'Networking Tools'),
                ('ITEM10015', 'Graphics Card', 299.99, 3, '2025-04-07', 'Computer Parts'),
                ('ITEM10016', 'Computer Keyboard', 266.22, 5, '2025-04-07', 'Computer Parts')
            ]
            cursor.executemany("""INSERT INTO items (item_id, name, price, quantity, date, category) 
                              VALUES (%s, %s, %s, %s, %s, %s)""", test_items)
        
        conn.commit()
        conn.close()
            
    except Exception as e:
        messagebox.showerror("Error", f"Database Setup Error: {str(e)}")

# Add this line right before showLoginWindow() call
if __name__ == "__main__":
    setupDatabase()
    showLoginWindow()