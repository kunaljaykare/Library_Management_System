import tkinter as tk
from tkinter import messagebox
from database import cursor, conn

def remove_book(frame):

    # Clear previous content
    for widget in frame.winfo_children():
        widget.destroy()

    frame.configure(bg="#ecf0f1")

    # Title
    tk.Label(
        frame,
        text="Remove Book",
        font=("Arial",20,"bold"),
        bg="#ecf0f1"
    ).pack(pady=20)

    form = tk.Frame(frame, bg="#ecf0f1")
    form.pack(pady=10)

    tk.Label(form, text="Book Name", bg="#ecf0f1").grid(row=0, column=0, padx=10)
    book_entry = tk.Entry(form, width=30)
    book_entry.grid(row=0, column=1, padx=10)

    def delete_book():

        book = book_entry.get()

        if book == "":
            messagebox.showwarning("Warning", "Please enter a book name")
            return

        cursor.execute("SELECT * FROM books WHERE name=?", (book,))
        result = cursor.fetchone()

        if result:
            cursor.execute("DELETE FROM books WHERE name=?", (book,))
            conn.commit()

            messagebox.showinfo("Success", f"{book} removed successfully")

            book_entry.delete(0, tk.END)

        else:
            messagebox.showerror("Error", "Book not found")

    tk.Button(
        frame,
        text="Remove Book",
        bg="#e74c3c",
        fg="white",
        font=("Arial",11,"bold"),
        command=delete_book
    ).pack(pady=20)