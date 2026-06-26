import tkinter as tk
from tkinter import ttk
from datetime import date
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Cafe Shop")
root.geometry("900x650")

# -------------------- DATA ----------------
drinks_menu = {
    "Original Iced Latte": 8.00,
    "Americano":           8.00,
    "Caramel Latte":       9.00,
    "Matcha Latte":        8.00,
    "Cappuccino":          5.60,
}
foods_menu = {
    "Crispy Chicken Tacos":  26.00,
    "Popcorn Shrimp Tacos":  26.00,
    "Mexican Chicken Salad": 28.00,
    "Chicken Caesar Salad":  28.00,
}
desserts_menu = {
    "Tiramisu":         8.00,
    "Ice Cream":        7.00,
    "Cheesecake":      12.00,
    "Chocolate Donut":  8.00,
    "Blueberry Muffin":10.00,
}

# Each item gets an IntVar to track quantity (default 0)
drink_qty_vars   = {name: tk.IntVar(value=0) for name in drinks_menu}
food_qty_vars    = {name: tk.IntVar(value=0) for name in foods_menu}
dessert_qty_vars = {name: tk.IntVar(value=0) for name in desserts_menu}

SECTIONS = [
    ("Food",    foods_menu,    food_qty_vars),
    ("Drink",   drinks_menu,   drink_qty_vars),
    ("Dessert", desserts_menu, dessert_qty_vars),
]

# ----------------- IMAGE ------------------------
# Load a small logo image 

img_raw = Image.open("logo.jpg").resize((70, 70))

logo_img = ImageTk.PhotoImage(img_raw)

# ------------- FRAMES -------------------
# Two pages stacked — tkraise switches between them
menu_frame = tk.Frame(root)
bill_frame = tk.Frame(root)

for f in (menu_frame, bill_frame):
    f.place(relx=0, rely=0, relwidth=1, relheight=1)

def show_frame(f):
    f.tkraise()

# ----------------- HEADER -------------
def make_header(parent):# parent = the widget that contains other widgets
    #Logo on the left, title on the right — same on both pages.
    top = tk.Frame(parent)
    top.pack(fill="x", padx=10, pady=8)

    tk.Label(top, image=logo_img, relief="solid", bd=1).pack(side="left", padx=(0, 10))#relief = plain flat border
    tk.Label(top, text="Welcome To My Cafe' Shop",
             font=("Arial", 20, "bold"), relief="solid", bd=1
             ).pack(side="left", fill="x", expand=True, ipady=10)

# ----------------- MENU TABLE -----------------------
def make_table(parent, title, menu_dict, qty_vars, col): 
    #One menu section: title row + Name/Price/Qty columns.
    frame = tk.Frame(parent, relief="solid", bd=1)
    frame.grid(row=0, column=col, sticky="nsew", padx=4)
    parent.columnconfigure(col, weight=1)

    # Section title
    tk.Label(frame, text=title, font=("Arial", 12, "bold")).pack(anchor="w", padx=4)

    # Column headers
    header = tk.Frame(frame)
    header.pack(fill="x")
    tk.Label(header, text="Name",  relief="solid", bd=1, width=20).pack(side="left")
    tk.Label(header, text="Price", relief="solid", bd=1, width=6).pack(side="left")
    tk.Label(header, text="Qty",   relief="solid", bd=1, width=4).pack(side="left")

    # One row per item
    for name, price in menu_dict.items():
        row = tk.Frame(frame)
        row.pack(fill="x")
        tk.Label(row, text=name,          relief="solid", bd=1, width=20, anchor="w").pack(side="left")
        tk.Label(row, text=f"${price:.2f}",relief="solid", bd=1, width=6).pack(side="left")
        tk.Spinbox(row, from_=0, to=10, textvariable=qty_vars[name],
                   width=4, relief="solid").pack(side="left")

# ---------- MENU FRAME --------------------------
make_header(menu_frame)

# 3 tables side by side
tables_frame = tk.Frame(menu_frame)
tables_frame.pack(fill="both", expand=True, padx=10, pady=6)

for i, (title, menu, qty_vars) in enumerate(SECTIONS): # enumerate help combine drink, food and dessert in one section. 
    make_table(tables_frame, title, menu, qty_vars, i)

# Bottom bar: Subtotal label + Next button
bottom = tk.Frame(menu_frame)
bottom.pack(fill="x", padx=10, pady=8)
 
subtotal_var = tk.StringVar(value="0.00")
tk.Label(bottom, text="Subtotal : $", font=("Arial", 11, "underline")).pack(side="left")
tk.Label(bottom, textvariable=subtotal_var, relief="solid", bd=1, width=8).pack(side="left")
 
def update_subtotal(*args):# accept any number of section.
#Recalculate subtotal whenever any spinbox changes.
    total = sum(
        price * qty_vars[name].get()
        for _, menu, qty_vars in SECTIONS
        for name, price in menu.items()
    )
    subtotal_var.set(f"{total:.2f}")
 
# Watch every qty var — call update_subtotal on any change
for _, menu, qty_vars in SECTIONS:
    for var in qty_vars.values():
        var.trace_add("write", update_subtotal)
 
def go_to_bill():
# Subtotal already up to date, just switch page
    build_bill()
    show_frame(bill_frame)
 
tk.Button(bottom, text="Next →", command=go_to_bill).pack(side="right")
 

#------------- BILL FRAME -----------
make_header(bill_frame)

tk.Label(bill_frame, text="This is your items",
         relief="solid", bd=1, font=("Arial", 11)).pack(pady=(8, 4))

# Table headers:
bill_header = tk.Frame(bill_frame)
bill_header.pack(fill="x", padx=60)
tk.Label(bill_header, text="Name",  relief="solid", bd=1, width=30, anchor="w").pack(side="left")
tk.Label(bill_header, text="Qty",   relief="solid", bd=1, width=8).pack(side="left")
tk.Label(bill_header, text="Price", relief="solid", bd=1, width=10).pack(side="left")

bill_list = tk.Frame(bill_frame)
bill_list.pack(fill="both", expand=True, padx=60)

#Total
total_var = tk.StringVar(value="$0.00")
tk.Label(bill_frame, textvariable=total_var, font=("Arial", 12, "bold")).pack(anchor="e", padx=60)
 
def build_bill():
    for w in bill_list.winfo_children():
        w.destroy()
 
    total = 0
    for _, menu, qty_vars in SECTIONS:
        for name, price in menu.items():
            qty = qty_vars[name].get()
            if qty == 0: continue
            total += qty * price
            row = tk.Frame(bill_list)
            row.pack(fill="x")
            tk.Label(row, text=name,               relief="solid", bd=1, width=30, anchor="w").pack(side="left")
            tk.Label(row, text=qty,                 relief="solid", bd=1, width=8).pack(side="left")
            tk.Label(row, text=f"${qty*price:.2f}", relief="solid", bd=1, width=10).pack(side="left")
 
    total_var.set(f"${total:.2f}")


# Bottom bar
bill_bottom = tk.Frame(bill_frame)
bill_bottom.pack(fill="x", padx=10, pady=8)

tk.Button(bill_bottom, text="previous page",
          command=lambda: show_frame(menu_frame)).pack(side="left")
tk.Label(bill_bottom, text="Thank for shopping!",
         font=("Arial", 11)).pack(side="left", expand=True)
tk.Button(bill_bottom, text="home page",
          command=lambda: show_frame(menu_frame)).pack(side="right")

# --------------SHOW FRAME---------------------------
show_frame(menu_frame)
root.mainloop()
