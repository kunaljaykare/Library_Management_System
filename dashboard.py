import tkinter as tk
from database import cursor

def show_dashboard(frame):

    for w in frame.winfo_children():
        w.destroy()

    frame.configure(bg="#ecf0f1")

    # ===== Title =====
    tk.Label(
        frame,
        text="Dashboard",
        font=("Arial",22,"bold"),
        bg="#ecf0f1"
    ).pack(pady=20)

    # ===== Fetch Data =====
    cursor.execute("SELECT COUNT(*) FROM books")
    total_books = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM issued_books")
    issued = cursor.fetchone()[0]

    available = total_books - issued

    # ===== Cards Frame =====
    cards = tk.Frame(frame, bg="#ecf0f1")
    cards.pack(pady=20)

    def create_card(title, value, color):
        card = tk.Frame(cards, bg=color, width=200, height=100)
        card.pack(side="left", padx=20)

        tk.Label(
            card,
            text=title,
            bg=color,
            fg="white",
            font=("Arial",12,"bold")
        ).pack(pady=10)

        tk.Label(
            card,
            text=value,
            bg=color,
            fg="white",
            font=("Arial",18,"bold")
        ).pack()

    # ===== Dashboard Cards =====
    create_card("Total Books", total_books, "#3498db")
    create_card("Issued Books", issued, "#e74c3c")
    create_card("Available Books", available, "#27ae60")