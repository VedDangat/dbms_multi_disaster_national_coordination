import tkinter as tk
from tkinter import messagebox
from db_config import get_connection
import matplotlib.pyplot as plt


def analytics_window():

    win = tk.Toplevel()
    win.title("Analytics Dashboard")
    win.geometry("500x450")
    win.configure(bg="#16213E")

    tk.Label(win, text="Disaster Analytics Dashboard",
             font=("Arial",15,"bold"),
             bg="#16213E", fg="white").pack(pady=15)

    # ---------------------------------------
    # 1️⃣ Total Disaster Cases Chart
    # ---------------------------------------
    def disaster_cases_chart():

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT COUNT(*) FROM Flood")
        flood_count = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM Earthquake")
        earthquake_count = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM Wildfire")
        wildfire_count = cur.fetchone()[0]

        conn.close()

        disasters = ["Flood", "Earthquake", "Wildfire"]
        counts = [flood_count, earthquake_count, wildfire_count]

        plt.figure()
        plt.bar(disasters, counts)
        plt.title("Total Disaster Records")
        plt.xlabel("Disaster Type")
        plt.ylabel("Number of Cases")
        plt.show()

    # ---------------------------------------
    # 2️⃣ Resource Requirement Chart
    # ---------------------------------------
    def resource_requirement_chart():

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT SUM(ResourceRequired) FROM Flood")
        flood_res = cur.fetchone()[0] or 0

        cur.execute("SELECT SUM(ResourceRequired) FROM Earthquake")
        eq_res = cur.fetchone()[0] or 0

        cur.execute("SELECT SUM(ResourceRequired) FROM Wildfire")
        wf_res = cur.fetchone()[0] or 0

        conn.close()

        disasters = ["Flood", "Earthquake", "Wildfire"]
        resources = [flood_res, eq_res, wf_res]

        plt.figure()
        plt.bar(disasters, resources)
        plt.title("Total Resources Required")
        plt.xlabel("Disaster Type")
        plt.ylabel("Resources Needed")
        plt.show()

    # ---------------------------------------
    # 3️⃣ Warehouse Resource Distribution
    # ---------------------------------------
    def warehouse_distribution_chart():

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT ResourceType, SUM(QuantityAvailable)
            FROM Warehouse
            GROUP BY ResourceType
        """)

        data = cur.fetchall()
        conn.close()

        if not data:
            messagebox.showinfo("Info", "No Warehouse Data Found")
            return

        resource_types = [row[0] for row in data]
        quantities = [row[1] for row in data]

        plt.figure()
        plt.pie(quantities, labels=resource_types, autopct='%1.1f%%')
        plt.title("Warehouse Resource Distribution")
        plt.show()

    # ---------------------------------------
    # 4️⃣ Interstate Transfer Summary
    # ---------------------------------------
    def transfer_summary_chart():

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT ResourceType, SUM(Quantity)
            FROM InterstateTransfer
            GROUP BY ResourceType
        """)

        data = cur.fetchall()
        conn.close()

        if not data:
            messagebox.showinfo("Info", "No Transfer Data Found")
            return

        resource_types = [row[0] for row in data]
        quantities = [row[1] for row in data]

        plt.figure()
        plt.bar(resource_types, quantities)
        plt.title("Interstate Transfer Summary")
        plt.xlabel("Resource Type")
        plt.ylabel("Total Quantity Transferred")
        plt.show()

    # ---------------------------------------
    # Buttons
    # ---------------------------------------

    buttons = [
        ("Disaster Cases Chart", disaster_cases_chart),
        ("Resource Requirement Chart", resource_requirement_chart),
        ("Warehouse Distribution Chart", warehouse_distribution_chart),
        ("Transfer Summary Chart", transfer_summary_chart)
    ]

    for text, cmd in buttons:
        tk.Button(win,
                  text=text,
                  width=30,
                  bg="#0F3460",
                  fg="white",
                  font=("Arial",11,"bold"),
                  command=cmd).pack(pady=10)
