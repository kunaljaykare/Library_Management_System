import tkinter as tk
from login import login_screen
from dashboard import show_dashboard
from books import manage_books
from issue_return import issue_book
from return_book import return_book
from remove_book import remove_book

def start_app():

    root=tk.Tk()
    root.title("Library Management System")
    root.geometry("1000x600")

    sidebar=tk.Frame(root,bg="#2c3e50",width=200)
    sidebar.pack(side="left",fill="y")

    content=tk.Frame(root)
    content.pack(side="right",expand=True,fill="both")

    tk.Button(sidebar,text="Dashboard",width=20,
              command=lambda: show_dashboard(content)).pack(pady=10)

    tk.Button(sidebar,text="Books",width=20,
              command=lambda: manage_books(content)).pack(pady=10)

    tk.Button(sidebar,text="Issue Book",width=20,
              command=lambda: issue_book(content)).pack(pady=10)

    tk.Button(sidebar,text="Return Book",width=20,
              command=lambda: return_book(content)).pack(pady=10)
    tk.Button(sidebar,text="Remove Book",width=20,
              command=lambda: remove_book(content)).pack(pady=10)

    show_dashboard(content)

    root.mainloop()

login_screen(start_app)