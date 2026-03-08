import tkinter as tk
from database import cursor

def show_dashboard(frame):

    for w in frame.winfo_children():
        w.destroy()

    tk.Label(frame,text="Dashboard",font=("Arial",20)).pack()

    cursor.execute("SELECT COUNT(*) FROM books")
    total_books = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM issued_books")
    issued = cursor.fetchone()[0]

    tk.Label(frame,text=f"Total Books: {total_books}",font=("Arial",14)).pack(pady=10)
    tk.Label(frame,text=f"Issued Books: {issued}",font=("Arial",14)).pack(pady=10)