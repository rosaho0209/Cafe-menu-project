import tkinter as tk
from PIL import Image, ImageTk
import os
from datetime import date
today_date =date.today()

root=tk.Tk()
root.title("Cafe Menu")
root.geometry("600x600")
#----------DATA--------------
drinks_menu = {
    "Original Iced Latte":8,
    "Americano":8,
    "Caramel Latte":9,
    "Matcha Latte":8,
    "Cappuccino":5.6,
    }
foods_menu = {
    "Crispy Chicken Tacos":26,
    "Popcorn Shrimp Tacos":26,
    "Mexican Chicken Salad":28,
    "Chicken Caesar Salad":28,
    }

drink_qty_vars = {name: tk.IntVar(value=0) for name in drinks_menu}
food_qty_vars  = {name: tk.IntVar(value=0) for name in foods_menu}

#--------FRAMES---------------------
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

welcome_frame = tk.Frame(root)
infor_frame = tk.Frame(root)
drinks_frame = tk.Frame(root)
foods_frame = tk.Frame(root)
order_frame = tk.Frame(root)
for frame in (welcome_frame,infor_frame, drinks_frame, foods_frame, order_frame):
    frame.grid(row=0, column=0, sticky="nsew")
#-------ORDER SCREEN-----------------
date_label =tk.Label(order_frame, text=f"Today's date is: {today_date} ", font=("Arial", 12)).pack(pady=10)
order_label=tk.Label(order_frame, text="This is your order", font=("Palatino", 26)).pack(pady=20)
order_list_frame = tk.Frame(order_frame)
order_list_frame.pack()
label_sum_order = tk.Label(order_frame, text="Total: $0.00", font=("Arial", 16), fg="green")
label_sum_order.pack()

#----------FUNCTION-------------
def show_frame(frame):
    frame.tkraise()

# function for the list of product and calculate total price at Order screen.     
def sum_order():
    for widget in order_list_frame.winfo_children():
        widget.destroy()

    total = 0

    for item, price in drinks_menu.items():
        qty = drink_qty_vars[item].get()
        if qty > 0:
            subtotal = qty * price
            total += subtotal
            tk.Label(order_list_frame, text=f"{item} x{qty}  —  ${subtotal:.2f}", font=("Arial", 13)).pack(anchor="w", padx=30)

    for item, price in foods_menu.items():
        qty = food_qty_vars[item].get()
        if qty > 0:
            subtotal = qty * price
            total += subtotal
            tk.Label(order_list_frame, text=f"{item} x{qty}  —  ${subtotal:.2f}", font=("Arial", 13)).pack(anchor="w", padx=30)

    label_sum_order.config(text=f"Total: ${total:.2f}")
    
# Fixed error 1- function for the date. 
def update_date():
    today_date = datetime.now().strftime("%A, %d, %B, %Y")
    date_label.config(text=today_date)
    
    
#--------WELCOME SCREEN(appear first when programme open)
title = tk.Label(welcome_frame,text="Welcome to my Cafe shop", font=("Palatino", 26))
title.grid(row=0, column=0, pady=20)

img = Image.open("menu.webp").resize((200, 350), Image.Resampling.LANCZOS)
photo = ImageTk.PhotoImage(img)
tk.Label(welcome_frame, image=photo).grid(row=1, column=0, pady=10)

start_button = tk.Button(
    welcome_frame,
    text="Start your order",
    font=("Arial", 10),
    command=lambda:show_frame(infor_frame)
)
start_button.grid(row=2, column=0, pady=10)

#-----------INFORMATION SCREEN------------------
date_label =tk.Label(infor_frame, text=f"Today's date is: {today_date} ", font=("Arial", 12))
date_label.grid(row=0, column=0, pady=20)

title = tk.Label(infor_frame, text="Please choose your order", font=("Palatino", 26))
title.grid(row=1, column=0, pady=10)

start_button = tk.Button(
    infor_frame,
    text="Drink",
    command=lambda:show_frame(drinks_frame)
)
start_button.grid(row=2, column=0, pady=20)

start_button = tk.Button(
    infor_frame,
    text="Food",
    command=lambda:show_frame(foods_frame)
)
start_button.grid(row=3, column=0, pady=20)

#---------DRINK SCREEN------------
tk.Label(drinks_frame, text="--- Drinks ---", font=("Palatino", 26), fg="blue").pack(pady=30)

# display list of items. 
for item, price in drinks_menu.items():
    row = tk.Frame(drinks_frame)
    row.pack(fill="x", padx=30, pady=3)
    tk.Label(row, text=f"{item}  (${price})",font=("Arial", 15), width=28, anchor="w").pack(side="left")
    tk.Spinbox(row, from_=0, to=10, textvariable=drink_qty_vars[item], width=8).pack(side="left")# This will let user choose the quantity.

food_button=tk.Button(
    drinks_frame,
    text="Food",
    command=lambda: show_frame(foods_frame)
).pack(pady=10)

#-----------FOOD SCREEN------------
tk.Label(foods_frame, text="--- Foods ---", font=("Palatino", 16), fg="red").pack(pady=20)

# display list of items.  
for item, price in foods_menu.items():
    row = tk.Frame(foods_frame)
    row.pack(fill="x", padx=30, pady=3)
    tk.Label(row, text=f"{item}  (${price})",font=("Arial",15), width=28, anchor="w").pack(side="left")
    tk.Spinbox(row, from_=0, to=10, textvariable=food_qty_vars[item], width=8).pack(side="left") # This will let user choose the quantity.

# button to go back drink screen if user want to order again. 
drink_button=tk.Button(
    foods_frame,
    text="Drink",
    command=lambda: show_frame(drinks_frame)
).pack(pady=10)

# button works to show both order screen and function works for total price.
total_button=tk.Button(
    foods_frame,
    text="Total",
    command=lambda:[show_frame(order_frame), sum_order()]
).pack(pady=10)


#----------START-----------------
show_frame(welcome_frame)
root.mainloop()







    
