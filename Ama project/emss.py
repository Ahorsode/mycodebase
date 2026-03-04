import tkinter as tk
from tkinter import messagebox, simpledialog

class EMSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Florence's Event Management System")
        self.root.geometry("400x300")
        self.root.configure(bg="#f0f0f0")

        # Title Label
        self.label = tk.Label(
            root, 
            text="Event Management System", 
            font=("Helvetica", 16, "bold"), 
            bg="#f0f0f0", 
            fg="#333333"
        )
        self.label.pack(pady=20)

        # User Button
        self.user_button = tk.Button(
            root, 
            text="User 🪄", 
            font=("Helvetica", 12), 
            bg="#4CAF50", 
            fg="white", 
            width=15, 
            command=self.user_action
        )
        self.user_button.pack(pady=10)

        # Admin Button
        self.admin_button = tk.Button(
            root, 
            text="Admin", 
            font=("Helvetica", 12), 
            bg="#2196F3", 
            fg="white", 
            width=15, 
            command=self.admin_action
        )
        self.admin_button.pack(pady=10)

        # Exit Button
        self.exit_button = tk.Button(
            root, 
            text="Exit", 
            font=("Helvetica", 12), 
            bg="#f44336", 
            fg="white", 
            width=15, 
            command=self.exit_action
        )
        self.exit_button.pack(pady=10)

    def user_action(self):
        # Call the user module's main function
        self.root.withdraw()  # Hide the main window
        try: 
            import user
         
        finally:
            self.root.deiconify()  # Show the main window again

    def admin_action(self):
        # Prompt for admin password
        password = simpledialog.askstring(
            "Admin Login", 
            "Enter password:", 
            show="*", 
            parent=self.root
        )
        if password == "admin":
            self.root.withdraw()  # Hide the main window
            try:
                import admin
            finally:
                self.root.deiconify()  # Show the main window again
        elif password is not None:
            messagebox.showerror("Error", "Incorrect password")
        # If password is None, user canceled the dialog, do nothing

    def exit_action(self):
        # Exit the application
        if messagebox.askokcancel("Exit", "Do you want to exit the application?"):
            self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = EMSApp(root)
    root.mainloop()