import tkinter as tk
from tkinter import *
from tkinter import font 


win =tk.Tk()
'''
def only_page1():
    style= font.Font(size=25)
    page6=Frame(win)
    page6.grid(row=0, column=0)
    Lb6= Label ( page6,text="Page6",font=style)
    Lb6.pack (pady=20)

'''
style= font.Font(size=25)
style1= font.Font(size=20)

page1=Frame(win)
page2=Frame(win)
page3=Frame(win)
page4=Frame(win)
page5=Frame(win)

page1.grid(row=0,column=0,sticky="nsew") 
page2.grid(row=0,column=0,sticky="nsew")        
page3.grid(row=0,column=0,sticky="nsew")
page4.grid(row=0,column=0,sticky="nsew")
page5.grid(row=0,column=0,sticky="nsew")      

Lb1= Label ( page1,text="Page1",font=style) 
Lb1.grid(row=0, column=0, pady=1,padx=90)
Lb2= Label(page2,text="Page2",font=style1)
Lb2.pack (pady=40)
Lb3= Label(page3,text="Page3",font=style)
Lb3.pack (pady=80)      
Lb4= Label(page4,text="Page4",font=style1)
Lb4.pack (pady=40)      
Lb5= Label(page5,text="Page5",font=style)
Lb5.pack(pady=90)
btn1 = Button(page1, text="Page2", command=lambda: page2.tkraise())
btn1.grid(row=3, column=4, pady=20)  # Use grid to place the button
btn2=Button(page2,text="Page3",command=lambda:page3.tkraise())
btn2.pack(pady=20)
btn3=Button(page3,text="Page4",command=lambda:page4.tkraise())      
btn3.pack(pady=20)
btn4=Button(page4,text="Page5",command=lambda:page5.tkraise())
btn4.pack(pady=20)
btn5=Button(page5,text="Page1",command=lambda:page1.tkraise())
btn5.pack(pady=20)          
btn6=Button(page5,text="Exit",command=win.quit)
btn6.pack(pady=20)
#only_page1()
page1.tkraise()

win.title("Page Link")
win.geometry("500x500")
win.configure(bg="#e6f7ff")  # Light cyan background
#win.resizable(False, False) 
#win.resizable(0,0)
# win.iconbitmap("icon.ico")
win.mainloop()