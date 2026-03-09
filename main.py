import tkinter as tk
from login import login_screen
from dashboard import show_dashboard
from books import manage_books
from issue_return import issue_book
from return_book import return_book
from remove_book import remove_book


def start_app():

    root = tk.Tk()
    root.title("Library Management System")
    root.geometry("1100x650")
    root.configure(bg="#1e1e2f")

    # ===== Header =====
    header = tk.Frame(root, bg="#34495e", height=60)
    header.pack(side="top", fill="x")

    title = tk.Label(
        header,
        text="Library Management System",
        font=("Arial", 20, "bold"),
        fg="white",
        bg="#34495e"
    )
    title.pack(pady=10)

    # ===== Sidebar =====
    sidebar = tk.Frame(root, bg="#2c3e50", width=220)
    sidebar.pack(side="left", fill="y")

    # ===== Content Area =====
    content = tk.Frame(root, bg="#ecf0f1")
    content.pack(side="right", expand=True, fill="both")

    # ===== Button Style Function =====
    def sidebar_button(text, command):
        btn = tk.Button(
            sidebar,
            text=text,
            command=lambda: command(content),
            width=20,
            height=2,
            bg="#34495e",
            fg="white",
            font=("Arial", 11, "bold"),
            bd=0,
            cursor="hand2"
        )
        btn.pack(pady=10, padx=10)

    # ===== Navigation Buttons =====
    sidebar_button("Dashboard", show_dashboard)
    sidebar_button("Books", manage_books)
    sidebar_button("Issue Book", issue_book)
    sidebar_button("Return Book", return_book)
    sidebar_button("Remove Book", remove_book)

    show_dashboard(content)

    root.mainloop()


login_screen(start_app)