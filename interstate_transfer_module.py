import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from db_config import get_connection

def interstate_transfer_window():
    win = tk.Toplevel()
    win.title("Interstate Resource Transfer")
    win.geometry("500x650")
    win.configure(bg="#16213E")

    tk.Label(win, text="Interstate Transfer Module",
             font=("Arial",15,"bold"),
             bg="#16213E", fg="white").pack(pady=15)

    entries = {}

    # -------- Transfer ID --------
    tk.Label(win,text="TransferID",bg="#16213E",fg="white").pack()
    entries["TransferID"] = tk.Entry(win,width=30)
    entries["TransferID"].pack(pady=5)

    # -------- From State --------
    tk.Label(win,text="FromState",bg="#16213E",fg="white").pack()
    entries["FromState"] = tk.Entry(win,width=30)
    entries["FromState"].pack(pady=5)

    # -------- To State --------
    tk.Label(win,text="ToState",bg="#16213E",fg="white").pack()
    entries["ToState"] = tk.Entry(win,width=30)
    entries["ToState"].pack(pady=5)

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

    # -------- Quantity --------
    tk.Label(win,text="Quantity",bg="#16213E",fg="white").pack()
    entries["Quantity"] = tk.Entry(win,width=30)
    entries["Quantity"].pack(pady=5)

    # -------- Transfer Date --------
    tk.Label(win,text="TransferDate (YYYY-MM-DD)",bg="#16213E",fg="white").pack()
    entries["TransferDate"] = tk.Entry(win,width=30)
    entries["TransferDate"].pack(pady=5)

    # -------------------------------------------------
    # INSERT WITH STOCK MANAGEMENT LOGIC
    # -------------------------------------------------

    def insert():

        transfer_id = entries["TransferID"].get()
        from_state = entries["FromState"].get()
        to_state = entries["ToState"].get()
        resource = resource_combo.get()
        quantity = int(entries["Quantity"].get())
        date = entries["TransferDate"].get()

        conn = get_connection()
        cur = conn.cursor()

        # 1️⃣ Check available stock in FROM state
        cur.execute("""
        SELECT QuantityAvailable FROM Warehouse
        WHERE State=%s AND ResourceType=%s
        """,(from_state, resource))

        result = cur.fetchone()

        if not result:
            messagebox.showerror("Error",
                                 "No such resource in From State warehouse")
            conn.close()
            return

        available_stock = result[0]

        if available_stock < quantity:
            messagebox.showerror("Error",
                                 f"Insufficient Stock! Available: {available_stock}")
            conn.close()
            return

        # 2️⃣ Deduct from FROM state
        new_from_stock = available_stock - quantity

        cur.execute("""
        UPDATE Warehouse
        SET QuantityAvailable=%s
        WHERE State=%s AND ResourceType=%s
        """,(new_from_stock, from_state, resource))

        # 3️⃣ Add to TO state
        cur.execute("""
        SELECT QuantityAvailable FROM Warehouse
        WHERE State=%s AND ResourceType=%s
        """,(to_state, resource))

        result_to = cur.fetchone()

        if result_to:
            new_to_stock = result_to[0] + quantity
            cur.execute("""
            UPDATE Warehouse
            SET QuantityAvailable=%s
            WHERE State=%s AND ResourceType=%s
            """,(new_to_stock, to_state, resource))
        else:
            # If no warehouse entry exists → create new
            cur.execute("""
            INSERT INTO Warehouse
            (WarehouseID, State, City, ResourceType, QuantityAvailable)
            VALUES (NULL, %s, '', %s, %s)
            """,(to_state, resource, quantity))

        # 4️⃣ Insert transfer record
        cur.execute("""
        INSERT INTO InterstateTransfer
        VALUES (%s,%s,%s,%s,%s,%s)
        """,(transfer_id, from_state, to_state,
             resource, quantity, date))

        conn.commit()
        conn.close()

        messagebox.showinfo("Success",
                            "Transfer Completed & Stock Updated Successfully")

    # -------------------------------------------------
    # SEARCH
    # -------------------------------------------------

    def search():
        conn=get_connection()
        cur=conn.cursor()
        cur.execute("SELECT * FROM InterstateTransfer WHERE TransferID=%s",
                    (entries["TransferID"].get(),))
        row=cur.fetchone()
        conn.close()

        if row:
            entries["TransferID"].delete(0,tk.END)
            entries["TransferID"].insert(0,row[0])

            entries["FromState"].delete(0,tk.END)
            entries["FromState"].insert(0,row[1])

            entries["ToState"].delete(0,tk.END)
            entries["ToState"].insert(0,row[2])

            resource_combo.set(row[3])

            entries["Quantity"].delete(0,tk.END)
            entries["Quantity"].insert(0,row[4])

            entries["TransferDate"].delete(0,tk.END)
            entries["TransferDate"].insert(0,row[5])

    # -------------------------------------------------
    # DELETE
    # -------------------------------------------------

    def delete():
        conn=get_connection()
        cur=conn.cursor()
        cur.execute("DELETE FROM InterstateTransfer WHERE TransferID=%s",
                    (entries["TransferID"].get(),))
        conn.commit()
        conn.close()
        messagebox.showinfo("Deleted","Transfer Deleted")

    # -------------------------------------------------
    # BUTTONS
    # -------------------------------------------------

    button_style = {
        "width":20,
        "fg":"white",
        "font":("Arial",10,"bold")
    }

    tk.Button(win,text="Insert Transfer",
              bg="#0F3460",command=insert,
              **button_style).pack(pady=8)

    tk.Button(win,text="Search",
              bg="#E94560",command=search,
              **button_style).pack(pady=8)

    tk.Button(win,text="Delete",
              bg="#0F3460",command=delete,
              **button_style).pack(pady=8)
