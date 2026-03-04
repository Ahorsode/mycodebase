import tkinter as tk
from tkinter import ttk

def show_frame(frame_name):
    # Raise the desired frame to the top
    frame = frames[frame_name]
    frame.tkraise()

def open_second_window():
    # Create a new Toplevel window
    second_window = tk.Toplevel(root)
    second_window.title("Second Window")
    second_window.geometry("300x200")
    label = ttk.Label(second_window, text="This is a secondary window!")
    label.pack(pady=20)

# Initialize the main application window
root = tk.Tk()
root.title("Multi-Interface Example")
root.geometry("400x300")

# Create a container to hold all frames
container = tk.Frame(root)
container.pack(fill="both", expand=True)

# Dictionary to hold all frames/pages
frames = {}

# Start Page
start_page = tk.Frame(container)
frames["StartPage"] = start_page
start_page.grid(row=0, column=0, sticky="nsew")

start_label = ttk.Label(start_page, text="Start Page")
start_label.pack(pady=10)

start_button1 = ttk.Button(start_page, text="Go to Page 1", 
                           command=lambda: show_frame("Page1"))
start_button1.pack(pady=5)

start_button2 = ttk.Button(start_page, text="Open New Window", 
                           command=open_second_window)
start_button2.pack(pady=5)

# Page 1
page1 = tk.Frame(container)
frames["Page1"] = page1
page1.grid(row=0, column=0, sticky="nsew")

page1_label = ttk.Label(page1, text="Page 1")
page1_label.pack(pady=10)

page1_button = ttk.Button(page1, text="Back to Start Page", 
                          command=lambda: show_frame("StartPage"))
page1_button.pack(pady=5)

# Show the initial frame (StartPage)
show_frame("StartPage")

# Run the application
root.mainloop()
