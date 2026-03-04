import tkinter as tk
from tkinter import ttk, messagebox

class HospitalManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1000x900")
        
        # Define color scheme
        self.colors = {
            'primary': '#2caba5',    # Teal
            'secondary': '#000000',   # Black
            'background': '#8e4ebf',  # Purple
            'text': '#000000',       # Black
            'button': '#000000',       # Darker blue
            'highlight': '#ffcc00',   # Yellow
            'accent': '#ff5733'       # Orange
        }

        # Configure root background
        self.root.configure(bg=self.colors['background'])

        # Create main frames with background colors
        self.top_frame = ttk.Frame(root, padding="10", style='Top.TFrame')
        self.top_frame.pack(fill=tk.X)
        
        self.main_frame = ttk.Frame(root, padding="10", style='Main.TFrame')
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Configure styles
        self.configure_styles()

        # Title
        title_label = ttk.Label(self.top_frame, 
                                text="Hospital Management System", 
                                font=("Arial", 24, "bold"),
                                style='Title.TLabel')
        title_label.pack(pady=10)

        # Buttons for different functions
        self.create_buttons()

        # Patient list
        self.create_patient_list()

    def configure_styles(self):
        # Create custom styles
        style = ttk.Style()
        style.configure('Top.TFrame', background=self.colors['background'])
        style.configure('Main.TFrame', background=self.colors['background'])
        style.configure('Title.TLabel', 
                        background=self.colors['background'],
                        foreground=self.colors['primary'])
        
        # Custom button style
        style.configure('Custom.TButton',
                        background=self.colors['button'],
                        foreground='blue',
                        padding=(20, 10),
                        font=('Arial', 10, 'bold'))
        
        # Highlighted button style
        style.map('Custom.TButton',
                  background=[('active', self.colors['highlight'])])

    def create_buttons(self):
        button_frame = ttk.Frame(self.main_frame, style='Main.TFrame')
        button_frame.pack(fill=tk.X, pady=10)

        buttons = [
            ("Add Patient", self.add_patient),
            ("View Patient", self.view_patient),
            ("Delete Patient", self.delete_patient)
        ]

        for text, command in buttons:
            btn = ttk.Button(button_frame, text=text, 
                             command=command, style='Custom.TButton')
            btn.pack(side=tk.LEFT, padx=5)

    def create_patient_list(self):
        # Create treeview with custom style
        style = ttk.Style()
        style.configure("Custom.Treeview",
                        background=self.colors['background'],
                        foreground=self.colors['text'],
                        fieldbackground=self.colors['background'])
        style.configure("Custom.Treeview.Heading",
                        background=self.colors['primary'],
                        foreground='white',
                        font=('Arial', 10, 'bold'))

        columns = ("ID", "Name", "Age", "Gender", "Contact")
        self.tree = ttk.Treeview(self.main_frame, columns=columns, 
                                 show="headings",
                                 style="Custom.Treeview")

        # Set column headings
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        self.tree.pack(fill=tk.BOTH, expand=True, pady=10)

    def add_patient(self):
        messagebox.showinfo("Add Patient", "Add Patient functionality to be implemented")

    def view_patient(self):
        messagebox.showinfo("View Patient", "View Patient functionality to be implemented")

    def delete_patient(self):
        messagebox.showinfo("Delete Patient", "Delete Patient functionality to be implemented")

if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalManagementSystem(root)
    root.mainloop()