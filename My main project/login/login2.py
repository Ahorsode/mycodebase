import tkinter as tk
from tkinter import ttk, messagebox

# ======================
# CONCEPT 1: Clean Medical Professional
# ======================
class CleanMedicalLogin:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Hospital Staff Login")
        self.root.geometry("400x400")
        self.setup_ui()
        
    def setup_ui(self):
        # Color scheme
        bg_color = "#009688"  # Teal
        accent_color = "#FF5252"  # Red
        
        # Main container
        container = tk.Frame(self.root, bg=bg_color)
        container.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header = tk.Frame(container, bg=bg_color)
        header.pack(pady=20)
        tk.Label(header, text="🩺 HOSPITAL LOGIN", font=("Arial", 16), 
                bg=bg_color, fg="white").pack()
        
        # Login form
        form_frame = tk.Frame(container, bg="white", padx=20, pady=20)
        form_frame.pack(padx=40, pady=10, fill=tk.BOTH, expand=True)
        
        # Role selection
        tk.Label(form_frame, text="Role:", bg="white").grid(row=0, column=0, sticky="w")
        self.role_var = tk.StringVar(value="Doctor")
        roles = ["Doctor", "Nurse", "Admin"]
        role_menu = ttk.Combobox(form_frame, textvariable=self.role_var, values=roles)
        role_menu.grid(row=0, column=1, pady=5, sticky="ew")
        
        # Username
        tk.Label(form_frame, text="🆔 Username:", bg="white").grid(row=1, column=0, sticky="w")
        self.username_entry = ttk.Entry(form_frame)
        self.username_entry.grid(row=1, column=1, pady=5, sticky="ew")
        
        # Password
        tk.Label(form_frame, text="🔒 Password:", bg="white").grid(row=2, column=0, sticky="w")
        self.password_entry = ttk.Entry(form_frame, show="•")
        self.password_entry.grid(row=2, column=1, pady=5, sticky="ew")
        
        # Login button
        login_btn = tk.Button(form_frame, text="LOGIN", bg=accent_color, fg="white",
                             relief="flat", command=self.login)
        login_btn.grid(row=3, column=0, columnspan=2, pady=20, sticky="ew")
        
    def login(self):
        # Add actual authentication logic here
        messagebox.showinfo("Login", "Medical Professional Login Successful")
        self.root.destroy()

# ======================
# CONCEPT 2: Ghanaian Hospital Theme
# ======================
class GhanaHospitalLogin:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Ghana Health Service")
        self.root.geometry("450x500")
        self.setup_ui()
        
    def setup_ui(self):
        # Color scheme
        red = "#CE1126"
        gold = "#FCD116"
        green = "#006B3F"
        
        # Main container
        main_frame = tk.Frame(self.root, bg=red)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Language toggle
        lang_frame = tk.Frame(main_frame, bg=red)
        lang_frame.pack(pady=10, anchor="ne", padx=10)
        self.lang_var = tk.StringVar(value="en")
        tk.Radiobutton(lang_frame, text="English", variable=self.lang_var, 
                      value="en", bg=red, fg="white", selectcolor=green).pack(side=tk.LEFT)
        tk.Radiobutton(lang_frame, text="Twi", variable=self.lang_var, 
                      value="tw", bg=red, fg="white", selectcolor=green).pack(side=tk.LEFT)
        
        # Content container
        content = tk.Frame(main_frame, bg="white", padx=20, pady=20)
        content.pack(padx=30, pady=30, fill=tk.BOTH, expand=True)
        
        # Form elements
        self.create_localized_labels(content)
        
        # NHIS ID
        tk.Label(content, text="NHIS ID:", bg="white").grid(row=3, column=0, sticky="w")
        self.nhis_entry = ttk.Entry(content)
        self.nhis_entry.grid(row=3, column=1, pady=5, sticky="ew")
        
        # Mobile Money option
        self.momo_var = tk.BooleanVar()
        ttk.Checkbutton(content, text="Pay with Mobile Money", variable=self.momo_var,
                       style="Ghana.TCheckbutton").grid(row=4, column=0, columnspan=2, pady=10)
        
        # Login button
        login_btn = tk.Button(content, text="LOGIN", bg=gold, fg=green,
                             command=self.login)
        login_btn.grid(row=5, column=0, columnspan=2, pady=20, sticky="ew")
        
        # Configure style
        style = ttk.Style()
        style.configure("Ghana.TCheckbutton", background="white")
        
    def create_localized_labels(self, parent):
        self.labels = {
            "username": {"en": "Username", "tw": "Din a wɔde frɛ wo"},
            "password": {"en": "Password", "tw": "Password"}
        }
        
        tk.Label(parent, text=self.labels["username"][self.lang_var.get()], 
                bg="white").grid(row=0, column=0, sticky="w")
        self.username_entry = ttk.Entry(parent)
        self.username_entry.grid(row=0, column=1, pady=5, sticky="ew")
        
        tk.Label(parent, text=self.labels["password"][self.lang_var.get()], 
                bg="white").grid(row=1, column=0, sticky="w")
        self.password_entry = ttk.Entry(parent, show="•")
        self.password_entry.grid(row=1, column=1, pady=5, sticky="ew")
        
    def login(self):
        # Add localization-aware authentication
        messagebox.showinfo("Login", "Akwaaba! Login Successful")
        self.root.destroy()

# ======================
# CONCEPT 3: Emergency Room Interface
# ======================
class EmergencyRoomLogin:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ER Login")
        self.root.geometry("600x400")
        self.setup_ui()
        
    def setup_ui(self):
        # Color scheme
        bg_color = "#2C3E50"  # Dark navy
        accent_color = "#00FF87"  # Neon green
        
        # Configure root bg
        self.root.config(bg=bg_color)
        
        # Blinking header
        self.header = tk.Label(self.root, text="⚠ ER STAFF LOGIN ⚠", 
                             font=("Impact", 18), bg=bg_color, fg=accent_color)
        self.header.pack(pady=20)
        self.blink_state = False
        self.toggle_blink()
        
        # Main container
        form_frame = tk.Frame(self.root, bg=bg_color)
        form_frame.pack(pady=20)
        
        # Large input fields
        ttk.Label(form_frame, text="Username:", background=bg_color, 
                 foreground=accent_color).grid(row=0, column=0, padx=10, pady=10)
        self.user_entry = ttk.Entry(form_frame, width=25, font=("Arial", 12))
        self.user_entry.grid(row=0, column=1, pady=10)
        
        ttk.Label(form_frame, text="Password:", background=bg_color, 
                 foreground=accent_color).grid(row=1, column=0, padx=10, pady=10)
        self.pass_entry = ttk.Entry(form_frame, show="•", width=25, font=("Arial", 12))
        self.pass_entry.grid(row=1, column=1, pady=10)
        
        # Biometric button
        bio_btn = tk.Button(form_frame, text="🔒 FINGERPRINT LOGIN", 
                           bg=accent_color, fg=bg_color, command=self.biometric_login)
        bio_btn.grid(row=2, column=0, columnspan=2, pady=20, sticky="ew")
        
        # Status panel
        status_frame = tk.Frame(self.root, bg="#1A242D")
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        tk.Label(status_frame, text="TRAUMA ALERT: CRITICAL CASE IN OR 3", 
                fg=accent_color, bg="#1A242D").pack(pady=5)
        
    def toggle_blink(self):
        new_color = "#2C3E50" if self.blink_state else "#00FF87"
        self.header.config(fg=new_color)
        self.blink_state = not self.blink_state
        self.root.after(500, self.toggle_blink)
        
    def biometric_login(self):
        messagebox.showinfo("Biometric", "Fingerprint scan initiated")
        self.root.destroy()

# ======================
# Run Selected Interface
# ======================
if __name__ == "__main__":
    # Uncomment the interface you want to run:
    
    # Clean medical interface
    # CleanMedicalLogin().root.mainloop()
    
    # Ghanaian hospital interface
    # GhanaHospitalLogin().root.mainloop()
    
    # Emergency room interface
    EmergencyRoomLogin().root.mainloop()