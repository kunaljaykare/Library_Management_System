import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from database import cursor, conn

def return_book(frame):

    # Clear previous widgets
    for widget in frame.winfo_children():
        widget.destroy()

    frame.configure(bg="#ecf0f1")

    # Title
    tk.Label(
        frame,
        text="Return Book",
        font=("Arial",20,"bold"),
        bg="#ecf0f1"
    ).pack(pady=20)

    form = tk.Frame(frame, bg="#ecf0f1")
    form.pack(pady=10)

    tk.Label(form, text="Book Name", bg="#ecf0f1").grid(row=0, column=0, padx=10)
    book_entry = tk.Entry(form, width=30)
    book_entry.grid(row=0, column=1, padx=10)

    def return_action():

        book = book_entry.get()

        if book == "":
            messagebox.showwarning("Warning","Please enter book name")
            return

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

            book_entry.delete(0, tk.END)

        else:
            messagebox.showerror("Error", "Book record not found")

    tk.Button(
        frame,
        text="Return Book",
        bg="#3498db",
        fg="white",
        font=("Arial",11,"bold"),
        command=return_action
    ).pack(pady=20)