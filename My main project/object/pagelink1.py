import tkinter as tk
from tkinter import ttk

# Initialize the main application window
BOI = tk.Tk()
BOI.title("Multi-Interface Example")
BOI.geometry("400x300")

# Create a container to hold all frames
container = tk.Frame(BOI)
container.pack(fill="both", expand=True)

# Dictionary to hold all frames/pages
frames = {}

# Start Page
start_page = tk.Frame(container)
frames["StartPage"] = start_page
start_page.grid(row=0, column=0, sticky="nsew")

start_label = ttk.Label(start_page, text="Start Page")
start_label.pack(pady=10)

start_button1 = ttk.Button(start_page, text="Go to Page 1")
start_button1.pack(pady=5)

start_button2 = ttk.Button(start_page, text="Open New Window")
start_button2.pack(pady=5)

# Page 1
page1 = tk.Frame(container)
frames["Page1"] = page1
page1.grid(row=0, column=0, sticky="nsew")

page1_label = ttk.Label(page1, text="Page 1")
page1_label.pack(pady=10)

page1_button = ttk.Button(page1, text="Back to Start Page")
page1_button.pack(pady=5)

# Configure button commands
start_button1.config(command=lambda: frames["Page1"].tkraise())
start_button2.config(command=lambda: tk.Toplevel(BOI).title("Second Window") or ttk.Label(tk.Toplevel(BOI), text="This is a secondary window!").pack(pady=20))
page1_button.config(command=lambda: frames["StartPage"].tkraise())

# Show the initial frame (StartPage)
frames["StartPage"].tkraise()

# Run the application
BOI.mainloop()
