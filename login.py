import tkinter as tk
from tkinter import messagebox

def login_screen(start_app):

    window = tk.Tk()
    window.title("Library Login")
    window.geometry("300x200")

    tk.Label(window,text="Library Login",font=("Arial",16)).pack(pady=10)

    username = tk.Entry(window)
    username.pack()

    password = tk.Entry(window,show="*")
    password.pack()

    def login():
        if username.get()=="admin" and password.get()=="1234":
            window.destroy()
            start_app()
        else:
            messagebox.showerror("Error","Invalid Login")

    tk.Button(window,text="Login",command=login).pack(pady=10)

    window.mainloop()