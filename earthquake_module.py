import tkinter as tk
from tkinter import messagebox
from db_config import get_connection

def earthquake_window():
    win=tk.Toplevel()
    win.title("Earthquake Management")
    win.geometry("500x600")
    win.configure(bg="#16213E")

    tk.Label(win,text="Earthquake Module",
             font=("Arial",15,"bold"),
             bg="#16213E",fg="white").pack(pady=10)

    fields=["EarthquakeID","State","City",
            "Magnitude","PeopleAffected",
            "ResourceRequired"]

    entries={}

    for field in fields:
        tk.Label(win,text=field,bg="#16213E",fg="white").pack()
        e=tk.Entry(win,width=30)
        e.pack(pady=5)
        entries[field]=e

    def insert():
        conn=get_connection()
        cur=conn.cursor()
        cur.execute("INSERT INTO Earthquake VALUES (%s,%s,%s,%s,%s,%s)",
                    tuple(e.get() for e in entries.values()))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success","Earthquake Added")

    def search():
        conn=get_connection()
        cur=conn.cursor()
        cur.execute("SELECT * FROM Earthquake WHERE EarthquakeID=%s",
                    (entries["EarthquakeID"].get(),))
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
        UPDATE Earthquake SET
        State=%s,City=%s,Magnitude=%s,
        PeopleAffected=%s,ResourceRequired=%s
        WHERE EarthquakeID=%s
        """,
        (entries["State"].get(),
         entries["City"].get(),
         entries["Magnitude"].get(),
         entries["PeopleAffected"].get(),
         entries["ResourceRequired"].get(),
         entries["EarthquakeID"].get()))
        conn.commit()
        conn.close()

    def delete():
        conn=get_connection()
        cur=conn.cursor()
        cur.execute("DELETE FROM Earthquake WHERE EarthquakeID=%s",
                    (entries["EarthquakeID"].get(),))
        conn.commit()
        conn.close()

    for text,cmd,color in [
        ("Insert",insert,"#0F3460"),
        ("Search",search,"#E94560"),
        ("Update",update,"#0F3460"),
        ("Delete",delete,"#E94560")
    ]:
        tk.Button(win,text=text,bg=color,
                  fg="white",width=20,
                  command=cmd).pack(pady=5)
