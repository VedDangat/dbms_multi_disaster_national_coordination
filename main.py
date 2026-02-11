import tkinter as tk

# Import All Modules
from flood_module import flood_window
from earthquake_module import earthquake_window
from wildfire_module import wildfire_window
from warehouse_module import warehouse_window
from interstate_transfer_module import interstate_transfer_window
from volunteer_module import volunteer_window
from analytics_module import analytics_window


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Multi-Disaster National Coordination System")
root.geometry("650x700")
root.configure(bg="#1A1A2E")

# ---------------- TITLE ----------------

tk.Label(
    root,
    text="National Disaster Coordination Dashboard",
    font=("Arial", 18, "bold"),
    bg="#1A1A2E",
    fg="white"
).pack(pady=25)


# ---------------- BUTTON STYLE ----------------

button_style = {
    "width": 35,
    "height": 2,
    "bg": "#0F3460",
    "fg": "white",
    "font": ("Arial", 12, "bold"),
    "bd": 0
}

# ---------------- MODULE BUTTONS ----------------

modules = [
    ("Flood Management", flood_window),
    ("Earthquake Management", earthquake_window),
    ("Wildfire Management", wildfire_window),
    ("Warehouse Management", warehouse_window),
    ("Interstate Transfer", interstate_transfer_window),
    ("Volunteer Management", volunteer_window),
    ("Analytics Dashboard", analytics_window)
]

for text, command in modules:
    tk.Button(root, text=text, command=command, **button_style).pack(pady=12)


# ---------------- RUN APP ----------------

root.mainloop()
