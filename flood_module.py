import tkinter as tk
from tkinter import messagebox
from db_config import get_connection

def flood_window():
    win = tk.Toplevel()
    win.title("Flood Management")
    win.geometry("500x600")
    win.configure(bg="#16213E")

    tk.Label(win, text="Flood Disaster Module",
             font=("Arial",15,"bold"),
             bg="#16213E", fg="white").pack(pady=10)

    fields = ["FloodID","State","City",
              "SeverityLevel","PeopleAffected",
              "ResourceRequired"]

    entries = {}

    for field in fields:
        tk.Label(win,text=field,bg="#16213E",fg="white").pack()
        e=tk.Entry(win,width=30)
        e.pack(pady=5)
        entries[field]=e

    def clear():
        for e in entries.values():
            e.delete(0,tk.END)

    def insert():
        conn=get_connection()
        cur=conn.cursor()
        cur.execute("INSERT INTO Flood VALUES (%s,%s,%s,%s,%s,%s)",
                    tuple(e.get() for e in entries.values()))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success","Flood Record Added")
        clear()

    def search():
        conn=get_connection()
        cur=conn.cursor()
        cur.execute("SELECT * FROM Flood WHERE FloodID=%s",
                    (entries["FloodID"].get(),))
        row=cur.fetchone()
        conn.close()
        if row:
            for i,key in enumerate(entries):
                entries[key].delete(0,tk.END)
                entries[key].insert(0,row[i])

    def update():
        conn=get_connection()
        cur=conn.cursor()
        cur.execute("""
        UPDATE Flood SET
        State=%s,City=%s,SeverityLevel=%s,
        PeopleAffected=%s,ResourceRequired=%s
        WHERE FloodID=%s
        """,
        (entries["State"].get(),
         entries["City"].get(),
         entries["SeverityLevel"].get(),
         entries["PeopleAffected"].get(),
         entries["ResourceRequired"].get(),
         entries["FloodID"].get()))
        conn.commit()
        conn.close()
        messagebox.showinfo("Updated","Flood Updated")

    def delete():
        conn=get_connection()
        cur=conn.cursor()
        cur.execute("DELETE FROM Flood WHERE FloodID=%s",
                    (entries["FloodID"].get(),))
        conn.commit()
        conn.close()
        clear()

    for text,cmd,color in [
        ("Insert",insert,"#0F3460"),
        ("Search",search,"#E94560"),
        ("Update",update,"#0F3460"),
        ("Delete",delete,"#E94560")
    ]:
        tk.Button(win,text=text,bg=color,
                  fg="white",width=20,
                  command=cmd).pack(pady=5)
