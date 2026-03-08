import tkinter as tk
from tkinter import ttk
from database import cursor, conn

def manage_books(frame):

    for w in frame.winfo_children():
        w.destroy()

    tk.Label(frame,text="Manage Books",font=("Arial",18)).pack()

    form = tk.Frame(frame)
    form.pack()

    name = tk.Entry(form)
    name.grid(row=0,column=0)

    author = tk.Entry(form)
    author.grid(row=0,column=1)

    qty = tk.Entry(form)
    qty.grid(row=0,column=2)

    def add_book():
        cursor.execute(
            "INSERT INTO books(name,author,quantity) VALUES(?,?,?)",
            (name.get(),author.get(),qty.get())
        )
        conn.commit()
        load()

    tk.Button(form,text="Add Book",command=add_book).grid(row=0,column=3)

    columns=("ID","Book","Author","Qty")
    table=ttk.Treeview(frame,columns=columns,show="headings")

    for c in columns:
        table.heading(c,text=c)

    table.pack()

    def load():
        for r in table.get_children():
            table.delete(r)

        cursor.execute("SELECT * FROM books")
        for row in cursor.fetchall():
            table.insert("",tk.END,values=row)

    load()