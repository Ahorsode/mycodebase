import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector

class UserApp:
    def __init__(self, root):
        self.root = root
        self.root.title("User - Event Management System")
        self.root.geometry("600x400")
        self.root.configure(bg="#f0f0f0")

        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="EMS"
        )
        self.cursor = self.db.cursor()

        # Title Label
        self.label = tk.Label(
            root, 
            text="Welcome to Ama's Event Management System", 
            font=("Helvetica", 16, "bold"), 
            bg="#f0f0f0", 
            fg="#333333"
        )
        self.label.pack(pady=20)

        # Buttons
        self.buy_button = tk.Button(
            root, 
            text="Buy Ticket", 
            font=("Helvetica", 12), 
            bg="#4CAF50", 
            fg="white", 
            width=15, 
            command=self.buy_ticket
        )
        self.buy_button.pack(pady=5)

        self.view_button = tk.Button(
            root, 
            text="View Event Details", 
            font=("Helvetica", 12), 
            bg="#2196F3", 
            fg="white", 
            width=15, 
            command=self.view_event
        )
        self.view_button.pack(pady=5)

        self.book_button = tk.Button(
            root, 
            text="Book a Seat", 
            font=("Helvetica", 12), 
            bg="#FFC107", 
            fg="black", 
            width=15, 
            command=self.book_seat
        )
        self.book_button.pack(pady=5)

        self.check_button = tk.Button(
            root, 
            text="Check-in/Check-out", 
            font=("Helvetica", 12), 
            bg="#FF5722", 
            fg="white", 
            width=15, 
            command=self.check_in_out
        )
        self.check_button.pack(pady=5)

        self.exit_button = tk.Button(
            root, 
            text="Exit", 
            font=("Helvetica", 12), 
            bg="#f44336", 
            fg="white", 
            width=15, 
            command=self.exit
        )
        self.exit_button.pack(pady=5)

    def buy_ticket(self):
        buy_window = tk.Toplevel(self.root)
        buy_window.title("Buy Ticket")
        buy_window.geometry("600x500")
        buy_window.configure(bg="#f0f0f0")

        # Fetch events with ticket sales
        self.cursor.execute("SELECT * FROM event1 WHERE ticket_sales='Yes'")
        events = self.cursor.fetchall()

        if not events:
            messagebox.showinfo("Info", "No events with ticket sales found.", parent=buy_window)
            buy_window.destroy()
            return

        tk.Label(buy_window, text="Select Event", font=("Helvetica", 12), bg="#f0f0f0").pack(pady=5)
        event_list = ttk.Treeview(buy_window, columns=("ID", "Name", "Date", "Venue"), show="headings")
        event_list.heading("ID", text="ID")
        event_list.heading("Name", text="Name")
        event_list.heading("Date", text="Date")
        event_list.heading("Venue", text="Venue")
        event_list.pack(pady=5, fill="both", expand=True)

        for event in events:
            event_list.insert("", "end", values=(event[0], event[1], event[5], event[3]))

        tk.Label(buy_window, text="Event ID", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        event_id_entry = tk.Entry(buy_window)
        event_id_entry.pack(pady=5)

        tk.Label(buy_window, text="Your Name", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        name_entry = tk.Entry(buy_window)
        name_entry.pack(pady=5)

        tk.Label(buy_window, text="Ticket Type", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        ticket_type = tk.StringVar(value="Regular")
        tk.Radiobutton(buy_window, text="Regular", variable=ticket_type, value="Regular", bg="#f0f0f0").pack()
        tk.Radiobutton(buy_window, text="VIP", variable=ticket_type, value="VIP", bg="#f0f0f0").pack()

        tk.Label(buy_window, text="Payment Method", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        payment_method = tk.StringVar(value="MOMO")
        tk.Radiobutton(buy_window, text="MOMO", variable=payment_method, value="MOMO", bg="#f0f0f0").pack()
        tk.Radiobutton(buy_window, text="Credit Card", variable=payment_method, value="Credit Card", bg="#f0f0f0").pack()

        tk.Label(buy_window, text="Payment Number", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        payment_number_entry = tk.Entry(buy_window)
        payment_number_entry.pack(pady=5)

        def submit():
            event_id = event_id_entry.get()
            name = name_entry.get()
            t_type = ticket_type.get()
            p_method = payment_method.get()
            p_number = payment_number_entry.get()

            if not (event_id and name and p_number):
                messagebox.showerror("Error", "All fields are required.", parent=buy_window)
                return

            try:
                event_id = int(event_id)
                self.cursor.execute("SELECT * FROM ticket_details WHERE event_id=%s", (event_id,))
                t_details = self.cursor.fetchone()
                if not t_details:
                    messagebox.showerror("Error", "Invalid event ID.", parent=buy_window)
                    return

                price = t_details[5] if t_type == "Regular" else t_details[4]
                self.cursor.execute("SELECT MAX(seat_number) FROM ticket_sales WHERE event_id=%s", (event_id,))
                seat = self.cursor.fetchone()[0]
                seat = 1 if seat is None else seat + 1

                sql = "INSERT INTO ticket_sales (event_id, ticket_type, seat_number, user_name, price) VALUES (%s, %s, %s, %s, %s)"
                val = (event_id, t_type, seat, name, price)
                self.cursor.execute(sql, val)
                self.db.commit()
                messagebox.showinfo("Success", f"Ticket purchased successfully! Seat number: {seat}", parent=buy_window)
                buy_window.destroy()
            except mysql.connector.Error as err:
                self.db.rollback()
                messagebox.showerror("Error", f"Database error: {err}", parent=buy_window)
            except ValueError:
                messagebox.showerror("Error", "Event ID must be a number.", parent=buy_window)

        tk.Button(buy_window, text="Purchase", command=submit, bg="#4CAF50", fg="white").pack(pady=10)

    def view_event(self):
        view_window = tk.Toplevel(self.root)
        view_window.title("View Event Details")
        view_window.geometry("600x400ärefter")

        tk.Label(view_window, text="Enter Event ID", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        event_id_entry = tk.Entry(view_window)
        event_id_entry.pack(pady=5)

        def display_event():
            try:
                event_id = int(event_id_entry.get())
                self.cursor.execute("SELECT * FROM event1 WHERE ID=%s", (event_id,))
                event = self.cursor.fetchone()

                if not event:
                    messagebox.showinfo("Info", "No event found.", parent=view_window)
                    return

                result = f"""
Event ID: {event[0]}
Name: {event[1]}
Starting Time: {event[2]}
Venue: {event[3]}
Details: {event[4]}
Date: {event[5]}
Closing Time: {event[6]}
Ticket Sales: {event[7]}
Status: {event[8]}
"""
                self.cursor.execute("SELECT * FROM protocol WHERE event_id=%s", (event_id,))
                protocol = self.cursor.fetchone()
                if protocol:
                    result += f"""
Dress Code: {protocol[2]}
Chair Person: {protocol[3]}
Venue Setup: {protocol[4]}
Other Protocols: {protocol[5]}
Entering Requirements: {protocol[6]}
"""
                self.cursor.execute("SELECT * FROM special_guests WHERE event_id=%s", (event_id,))
                guests = self.cursor.fetchall()
                if guests:
                    result += "\nSpecial Guests:\n"
                    for guest in guests:
                        result += f"Name: {guest[2]}, Title/Position: {guest[3]}\n"

                tk.Label(view_window, text=result, justify="left", bg="#f0f0f0", wraplength=550).pack(pady=10)
            except ValueError:
                messagebox.showerror("Error", "Event ID must be a number.", parent=view_window)

        tk.Button(view_window, text="View", command=display_event, bg="#2196F3", fg="white").pack(pady=5)

    def book_seat(self):
        book_window = tk.Toplevel(self.root)
        book_window.title("Book a Seat")
        book_window.geometry("600x400")

        self.cursor.execute("SELECT * FROM event1 WHERE ticket_sales='No'")
        events = self.cursor.fetchall()

        if not events:
            messagebox.showinfo("Info", "No events without ticket sales found.", parent=book_window)
            book_window.destroy()
            return

        tk.Label(book_window, text="Select Event", font=("Helvetica", 12), bg="#f0f0f0").pack(pady=5)
        event_list = ttk.Treeview(book_window, columns=("ID", "Name", "Date", "Venue"), show="headings")
        event_list.heading("ID", text="ID")
        event_list.heading("Name", text="Name")
        event_list.heading("Date", text="Date")
        event_list.heading("Venue", text="Venue")
        event_list.pack(pady=5, fill="both", expand=True)

        for event in events:
            event_list.insert("", "end", values=(event[0], event[1], event[5], event[3]))

        tk.Label(book_window, text="Event ID", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        event_id_entry = tk.Entry(book_window)
        event_id_entry.pack(pady=5)

        tk.Label(book_window, text="Your Name", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        name_entry = tk.Entry(book_window)
        name_entry.pack(pady=5)

        def submit():
            event_id = event_id_entry.get()
            name = name_entry.get()

            if not (event_id and name):
                messagebox.showerror("Error", "All fields are required.", parent=book_window)
                return

            try:
                event_id = int(event_id)
                self.cursor.execute("SELECT MAX(seat_number) FROM booking WHERE event_id=%s", (event_id,))
                seat = self.cursor.fetchone()[0]
                seat = 1 if seat is None else seat + 1

                sql = "INSERT INTO booking (event_id, seat_number, user_name) VALUES (%s, %s, %s)"
                val = (event_id, seat, name)
                self.cursor.execute(sql, val)
                self.db.commit()
                messagebox.showinfo("Success", f"Booking successful! Seat number: {seat}", parent=book_window)
                book_window.destroy()
            except mysql.connector.Error as err:
                self.db.rollback()
                messagebox.showerror("Error", f"Database error: {err}", parent=book_window)
            except ValueError:
                messagebox.showerror("Error", "Event ID must be a number.", parent=book_window)

        tk.Button(book_window, text="Book", command=submit, bg="#FFC107", fg="black").pack(pady=10)

    def check_in_out(self):
        check_window = tk.Toplevel(self.root)
        check_window.title("Check-in/Check-out")
        check_window.geometry("400x300")

        tk.Label(check_window, text="Event ID", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        event_id_entry = tk.Entry(check_window)
        event_id_entry.pack(pady=5)

        tk.Label(check_window, text="Your Name", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        name_entry = tk.Entry(check_window)
        name_entry.pack(pady=5)

        tk.Label(check_window, text="Seat Number", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        seat_entry = tk.Entry(check_window)
        seat_entry.pack(pady=5)

        tk.Label(check_window, text="Action", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=5)
        action = tk.StringVar(value="Check-In")
        tk.Radiobutton(check_window, text="Check-In", variable=action, value="Check-In", bg="#f0f0f0").pack()
        tk.Radiobutton(check_window, text="Check-Out", variable=action, value="Check-Out", bg="#f0f0f0").pack()

        def submit():
            event_id = event_id_entry.get()
            name = name_entry.get()
            seat = seat_entry.get()
            act = action.get()

            if not (event_id and name and seat):
                messagebox.showerror("Error", "All fields are required.", parent=check_window)
                return

            try:
                event_id = int(event_id)
                seat = int(seat)
                self.cursor.execute("SELECT ticket_sales FROM event1 WHERE ID=%s", (event_id,))
                event = self.cursor.fetchone()
                if not event:
                    messagebox.showerror("Error", "No event found.", parent=check_window)
                    return

                table = "ticket_sales" if event[0] == "Yes" else "booking"
                query = f"SELECT * FROM {table} WHERE event_id=%s AND seat_number=%s AND user_name=%s"
                self.cursor.execute(query, (event_id, seat, name))
                details = self.cursor.fetchone()

                if not details:
                    messagebox.showerror("Error", "Invalid name or seat number.", parent=check_window)
                    return

                sql = "INSERT INTO attendance (event_id, user_name, seat_number, check_in_or_out) VALUES (%s, %s, %s, %s)"
                val = (event_id, name, seat, act)
                self.cursor.execute(sql, val)
                self.db.commit()
                messagebox.showinfo("Success", f"{act} successful!", parent=check_window)
                check_window.destroy()
            except mysql.connector.Error as err:
                self.db.rollback()
                messagebox.showerror("Error", f"Database error: {err}", parent=check_window)
            except ValueError:
                messagebox.showerror("Error", "Event ID and Seat Number must be numbers.", parent=check_window)

        tk.Button(check_window, text="Submit", command=submit, bg="#FF5722", fg="white").pack(pady=10)

    def exit(self):
        self.db.close()
        self.root.destroy()

def main():
    root = tk.Tk()
    app = UserApp(root)
    root.mainloop()