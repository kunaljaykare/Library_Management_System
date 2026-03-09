import tkinter as tk
from tkinter import messagebox

def login_screen(start_app):

    window = tk.Tk()
    window.title("Library Login")
    window.geometry("350x250")
    window.configure(bg="#2c3e50")

    # Title
    tk.Label(
        window,
        text="Library Login",
        font=("Arial",20,"bold"),
        fg="white",
        bg="#2c3e50"
    ).pack(pady=20)

    form = tk.Frame(window, bg="#2c3e50")
    form.pack()

    # Username
    tk.Label(form,text="Username",fg="white",bg="#2c3e50").grid(row=0,column=0,pady=5)
    username = tk.Entry(form,width=25)
    username.grid(row=0,column=1,pady=5)

    # Password
    tk.Label(form,text="Password",fg="white",bg="#2c3e50").grid(row=1,column=0,pady=5)
    password = tk.Entry(form,width=25,show="*")
    password.grid(row=1,column=1,pady=5)

    def login():

        user = username.get()
        pwd = password.get()

        if user == "" or pwd == "":
            messagebox.showwarning("Warning","Please enter username and password")
            return

        if user == "admin" and pwd == "1234":
            window.destroy()
            start_app()
        else:
            messagebox.showerror("Error","Invalid Login")

    # Login Button
    tk.Button(
        window,
        text="Login",
        width=15,
        bg="#27ae60",
        fg="white",
        font=("Arial",11,"bold"),
        command=login
    ).pack(pady=20)

    window.mainloop()