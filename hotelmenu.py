# ...existing code...
menu = {
     'Pizza': 40,
     'Pasta': 50,
     'Salad':30,
     'Burger':60,
     'Coffee':80,
}

print("welcome to PYTHON Restaurant")
print("Pizza: Rs 40\nPasta: Rs 50\nSalad: Rs 30\nBurger: Rs 60\nCoffee: Rs 80")

order_total = 0

item_1 = input("Enter the name of item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} has been added to your order")


else:
    print(f"Ordered item {item_1} is not available yet!")

another_order = input("Do you want to order another item? (yes/no) ")   
if another_order == "yes":
    item_2 = input("Enter the name of second item  = ") 
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Your item {item_2} has been added to your order")
    else:
        print(f"Ordered item {item_2} is not available!")

print(f"the total amount of item to pay is {order_total}")