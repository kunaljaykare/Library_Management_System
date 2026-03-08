import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from database import cursor, conn

def return_book(frame):

    # clear previous widgets
    for widget in frame.winfo_children():
        widget.destroy()

    tk.Label(frame, text="Return Book", font=("Arial",18)).pack(pady=10)

    tk.Label(frame, text="Book Name").pack()
    book_entry = tk.Entry(frame)
    book_entry.pack(pady=5)

    def return_action():

        book = book_entry.get()

        cursor.execute(
            "SELECT issue_date FROM issued_books WHERE book=?",
            (book,)
        )

        data = cursor.fetchone()

        if data:

            issue_date = datetime.strptime(data[0], "%Y-%m-%d")
            today = datetime.now()

            days = (today - issue_date).days

            fine = 0

            # 7 days allowed
            if days > 7:
                fine = (days - 7) * 5

            cursor.execute(
                "DELETE FROM issued_books WHERE book=?",
                (book,)
            )

            cursor.execute(
                "UPDATE books SET quantity = quantity + 1 WHERE name=?",
                (book,)
            )

            conn.commit()

            messagebox.showinfo(
                "Book Returned",
                f"Book returned successfully\nFine: ₹{fine}"
            )

        else:
            messagebox.showerror("Error", "Book record not found")

    tk.Button(frame, text="Return Book", command=return_action)\
        .pack(pady=10)