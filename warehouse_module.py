import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from db_config import get_connection

def warehouse_window():
    win = tk.Toplevel()
    win.title("Warehouse Management")
    win.geometry("500x650")
    win.configure(bg="#16213E")

    tk.Label(win, text="Warehouse Module",
             font=("Arial",15,"bold"),
             bg="#16213E", fg="white").pack(pady=15)

    entries = {}

    # -------- WarehouseID --------
    tk.Label(win,text="WarehouseID",bg="#16213E",fg="white").pack()
    entries["WarehouseID"] = tk.Entry(win,width=30)
    entries["WarehouseID"].pack(pady=5)

    # -------- State --------
    tk.Label(win,text="State",bg="#16213E",fg="white").pack()
    entries["State"] = tk.Entry(win,width=30)
    entries["State"].pack(pady=5)

    # -------- City --------
    tk.Label(win,text="City",bg="#16213E",fg="white").pack()
    entries["City"] = tk.Entry(win,width=30)
    entries["City"].pack(pady=5)

    # -------- Resource Type Dropdown --------
    tk.Label(win,text="ResourceType",bg="#16213E",fg="white").pack()

    resource_options = [
        "Food",
        "Clothes",
        "Medicines",
        "Toys",
        "Water",
        "Blankets",
        "Sanitary Kits",
        "Baby Supplies",
        "Other"
    ]

    resource_combo = ttk.Combobox(win,
                                  values=resource_options,
                                  state="readonly",
                                  width=27)
    resource_combo.pack(pady=5)

    # Save reference
    entries["ResourceType"] = resource_combo

    # -------- Quantity --------
    tk.Label(win,text="QuantityAvailable",bg="#16213E",fg="white").pack()
    entries["QuantityAvailable"] = tk.Entry(win,width=30)
    entries["QuantityAvailable"].pack(pady=5)


    # ---------------- DATABASE FUNCTIONS ----------------

    def insert():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
        INSERT INTO Warehouse 
        (WarehouseID, State, City, ResourceType, QuantityAvailable)
        VALUES (%s,%s,%s,%s,%s)
        """,
        (entries["WarehouseID"].get(),
         entries["State"].get(),
         entries["City"].get(),
         resource_combo.get(),
         entries["QuantityAvailable"].get()))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success","Warehouse Added Successfully")

    def search():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM Warehouse WHERE WarehouseID=%s",
                    (entries["WarehouseID"].get(),))
        row = cur.fetchone()
        conn.close()

        if row:
            entries["WarehouseID"].delete(0,tk.END)
            entries["WarehouseID"].insert(0,row[0])

            entries["State"].delete(0,tk.END)
            entries["State"].insert(0,row[1])

            entries["City"].delete(0,tk.END)
            entries["City"].insert(0,row[2])

            resource_combo.set(row[3])

            entries["QuantityAvailable"].delete(0,tk.END)
            entries["QuantityAvailable"].insert(0,row[4])

    def update():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
        UPDATE Warehouse SET
        State=%s,
        City=%s,
        ResourceType=%s,
        QuantityAvailable=%s
        WHERE WarehouseID=%s
        """,
        (entries["State"].get(),
         entries["City"].get(),
         resource_combo.get(),
         entries["QuantityAvailable"].get(),
         entries["WarehouseID"].get()))
        conn.commit()
        conn.close()
        messagebox.showinfo("Updated","Warehouse Updated Successfully")

    def delete():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM Warehouse WHERE WarehouseID=%s",
                    (entries["WarehouseID"].get(),))
        conn.commit()
        conn.close()
        messagebox.showinfo("Deleted","Warehouse Deleted Successfully")


    # ---------------- BUTTONS ----------------

    button_style = {
        "width":20,
        "fg":"white",
        "font":("Arial",10,"bold")
    }

    tk.Button(win,text="Insert",bg="#0F3460",
              command=insert,**button_style).pack(pady=8)

    tk.Button(win,text="Search",bg="#E94560",
              command=search,**button_style).pack(pady=8)

    tk.Button(win,text="Update",bg="#0F3460",
              command=update,**button_style).pack(pady=8)

    tk.Button(win,text="Delete",bg="#E94560",
              command=delete,**button_style).pack(pady=8)
