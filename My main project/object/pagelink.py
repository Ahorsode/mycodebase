import tkinter as tk
from tkinter import ttk

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Multi-Interface Example")
        self.geometry("800x1000")
        
        # Create a container to hold all frames
        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)
        
        # Dictionary to hold all frames/pages
        self.frames = {}
        
        # Initialize frames
        for FrameClass in (StartPage, Page1):
            frame = FrameClass(self.container, self)
            self.frames[FrameClass.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")  # Stack frames on top of each other
        
        # Show the initial frame (StartPage)
        self.show_frame("StartPage")
    
    def show_frame(self, frame_name):
        # Raise the desired frame to the top
        frame = self.frames[frame_name]
        frame.tkraise()

    def open_second_window(self):
        # Create a new Toplevel window
        second_window = tk.Toplevel(self)
        second_window.title("Second Window")
        second_window.geometry("300x200")
        label = ttk.Label(second_window, text="This is a secondary window!")
        label.pack(pady=20)

class StartPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        label = ttk.Label(self, text="Start Page")
        label.pack(pady=10)
        
        # Button to go to Page 1
        button1 = ttk.Button(self, text="Go to Page 1", 
                            command=lambda: controller.show_frame("Page1"))
        button1.pack(pady=5)
        
        # Button to open a new window
        button2 = ttk.Button(self, text="Open New Window", 
                            command=controller.open_second_window)
        button2.pack(pady=5)

class Page1(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        label = ttk.Label(self, text="Page 1")
        label.pack(pady=10)
        
        # Button to return to the StartPage
        button = ttk.Button(self, text="Back to Start Page", 
                           command=lambda: controller.show_frame("StartPage"))
        button.pack(pady=5)

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()