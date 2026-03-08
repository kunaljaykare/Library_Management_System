import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from database import cursor, conn

def issue_book(frame):

    for w in frame.winfo_children():
        w.destroy()

    tk.Label(frame,text="Issue Book",font=("Arial",18)).pack()

    book=tk.Entry(frame)
    book.pack()

    student=tk.Entry(frame)
    student.pack()

    def issue():
        cursor.execute("SELECT quantity FROM books WHERE name=?",(book.get(),))
        result=cursor.fetchone()

        if result and result[0]>0:

            cursor.execute(
                "UPDATE books SET quantity=quantity-1 WHERE name=?",
                (book.get(),)
            )

            cursor.execute(
                "INSERT INTO issued_books(book,student,issue_date) VALUES(?,?,?)",
                (book.get(),student.get(),datetime.now().strftime("%Y-%m-%d"))
            )

            conn.commit()
            messagebox.showinfo("Success","Book Issued")

    tk.Button(frame,text="Issue",command=issue).pack()