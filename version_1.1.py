from datetime import date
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
print("Welcome to my Cafe shop")
today_date = date.today()
print("Today's date is: ", today_date)
user_name=input("Enter your name: ")
order_total = 0
order_list=[]
# User can choose to order drinks or not.
drinks_order=input("Do you want to order drink?(Yes/No)").lower() # The program can keep working when user type "Yes".
if drinks_order =="yes":
    print("\n".join(f"{drink:.<20} ${price}"
                    for drink, price in drinks_menu.items()))
    item_1 = input("Enter the name of item you want to order: ")
    if item_1 in drinks_menu:
        order_total += drinks_menu[item_1]
        order_list.append((item_1, drinks_menu[item_1]))
        print(f"Your item {item_1} has been added to your order.")
        print()
    else:
        print(f"Ordered item {item_1} is not available.")
    another_order = input("Do you want to add more?(Yes/No)").lower()
    if another_order == "yes":
        item_2=input("Enter the name of item: ")# add the function allow user enter lowercase. 
        if item_2 in drinks_menu:
            order_total += drinks_menu[item_2]
            order_list.append((item_2, drinks_menu[item_2]))
            print(f"Item {item_2} has been added.")
        else:
            print(f"Item {item_2} is not available.")
# Ask for food after item 2 added.
food_order = input("Do you want to order food? (Yes/No)").lower()
if food_order == "yes":
    print("\n".join(f"{food:.<30} ${price}"
                    for food, price in foods_menu.items()))
    item_3 = input("Enter the name of item you want: ")
    if item_3 in foods_menu:
        order_total += foods_menu[item_3]
        order_list.append((item_3, foods_menu[item_3]))
        print(f"Item {item_3} has been added.")
    else:
        print(f"Item {item_3} is not available.")

print("-----------------------YOUR ORDER---------------------")
print(f"Date: {today_date}")
print(f"Customer: {user_name}")
print("Items Ordered:")
for item, price in order_list:
    print(f"{item:.<30} ${price:.2f}")

print(f"The total amount of item is {order_total}")




        
