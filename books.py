import tkinter as tk
from tkinter import ttk
from database import cursor, conn

def manage_books(frame):

    # Clear frame
    for w in frame.winfo_children():
        w.destroy()

    # ===== Title =====
    tk.Label(
        frame,
        text="Manage Books",
        font=("Arial", 20, "bold"),
        bg="#ecf0f1"
    ).pack(pady=20)

    # ===== Form Section =====
    form = tk.Frame(frame, bg="#ecf0f1")
    form.pack(pady=10)

    tk.Label(form, text="Book Name", bg="#ecf0f1").grid(row=0, column=0, padx=10)
    name = tk.Entry(form, width=25)
    name.grid(row=1, column=0, padx=10)

    tk.Label(form, text="Author", bg="#ecf0f1").grid(row=0, column=1, padx=10)
    author = tk.Entry(form, width=25)
    author.grid(row=1, column=1, padx=10)

    tk.Label(form, text="Quantity", bg="#ecf0f1").grid(row=0, column=2, padx=10)
    qty = tk.Entry(form, width=10)
    qty.grid(row=1, column=2, padx=10)

    # ===== Add Book Function =====
    def add_book():
        cursor.execute(
            "INSERT INTO books(name,author,quantity) VALUES(?,?,?)",
            (name.get(), author.get(), qty.get())
        )
        conn.commit()

        name.delete(0, tk.END)
        author.delete(0, tk.END)
        qty.delete(0, tk.END)

        load()

    tk.Button(
        form,
        text="Add Book",
        bg="#27ae60",
        fg="white",
        font=("Arial", 10, "bold"),
        command=add_book
    ).grid(row=1, column=3, padx=10)

    # ===== Table Section =====
    table_frame = tk.Frame(frame)
    table_frame.pack(pady=20, fill="both", expand=True)

    columns = ("ID", "Book", "Author", "Qty")

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for c in columns:
        table.heading(c, text=c)
        table.column(c, anchor="center", width=150)

    table.pack(fill="both", expand=True)

    # ===== Load Data =====
    def load():
        for r in table.get_children():
            table.delete(r)

        cursor.execute("SELECT * FROM books")
        for row in cursor.fetchall():
            table.insert("", tk.END, values=row)

    load()