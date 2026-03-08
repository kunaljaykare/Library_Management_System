import tkinter as tk
from tkinter import messagebox
from database import cursor, conn

def remove_book(frame):

    # Clear previous content
    for widget in frame.winfo_children():
        widget.destroy()

    tk.Label(frame, text="Remove Book", font=("Arial",18)).pack(pady=10)

    tk.Label(frame, text="Book Name").pack()
    book_entry = tk.Entry(frame)
    book_entry.pack(pady=5)

    def delete_book():
        book = book_entry.get()

        cursor.execute("SELECT * FROM books WHERE name=?", (book,))
        result = cursor.fetchone()

        if result:
            cursor.execute("DELETE FROM books WHERE name=?", (book,))
            conn.commit()

            messagebox.showinfo("Success", f"{book} removed successfully")

        else:
            messagebox.showerror("Error", "Book not found")

    tk.Button(frame, text="Remove Book", command=delete_book)\
        .pack(pady=10)