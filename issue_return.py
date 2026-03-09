import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from database import cursor, conn

def issue_book(frame):

    for w in frame.winfo_children():
        w.destroy()

    frame.configure(bg="#ecf0f1")

    tk.Label(
        frame,
        text="Issue Book",
        font=("Arial",20,"bold"),
        bg="#ecf0f1"
    ).pack(pady=20)

    form = tk.Frame(frame, bg="#ecf0f1")
    form.pack(pady=10)

    # Book Name
    tk.Label(form,text="Book Name",bg="#ecf0f1").grid(row=0,column=0,padx=10,pady=5)
    book=tk.Entry(form,width=30)
    book.grid(row=0,column=1,padx=10,pady=5)

    # Student Name
    tk.Label(form,text="Student Name",bg="#ecf0f1").grid(row=1,column=0,padx=10,pady=5)
    student=tk.Entry(form,width=30)
    student.grid(row=1,column=1,padx=10,pady=5)

    def issue():

        book_name = book.get()
        student_name = student.get()

        if book_name == "" or student_name == "":
            messagebox.showerror("Error","Please fill all fields")
            return

        cursor.execute(
            "SELECT quantity FROM books WHERE name=?",
            (book_name,)
        )

        result = cursor.fetchone()

        if result is None:
            messagebox.showerror("Error","Book not found")
            return

        if result[0] <= 0:
            messagebox.showwarning("Unavailable","Book out of stock")
            return

        # Reduce quantity
        cursor.execute(
            "UPDATE books SET quantity=quantity-1 WHERE name=?",
            (book_name,)
        )

        # Add issued record
        cursor.execute(
            "INSERT INTO issued_books(book,student,issue_date) VALUES(?,?,?)",
            (
                book_name,
                student_name,
                datetime.now().strftime("%Y-%m-%d")
            )
        )

        conn.commit()

        messagebox.showinfo("Success","Book Issued Successfully")

        book.delete(0, tk.END)
        student.delete(0, tk.END)

    tk.Button(
        frame,
        text="Issue Book",
        bg="#3498db",
        fg="white",
        font=("Arial",11,"bold"),
        command=issue
    ).pack(pady=20)