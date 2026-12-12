
# Coffee Shop Management System

# Coffee Menu
menu = {
    1: {"name": "Espresso", "price": 80},
    2: {"name": "Cappuccino", "price": 120},
    3: {"name": "Latte", "price": 130},
    4: {"name": "Cold Coffee", "price": 100},
    5: {"name": "Hot Chocolate", "price": 110}
}

# Store customer orders
orders = []

print("=" * 40)
print("       WELCOME TO COFFEE CORNER")
print("=" * 40)

while True:
    print("\n----------- COFFEE MENU -----------")

    for number, item in menu.items():
        print(f"{number}. {item['name']} - Rs.{item['price']}")

    print("0. Finish Order")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 0:
            break

        if choice not in menu:
            print("Invalid choice! Please try again.")
            continue

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        item = menu[choice]
        amount = item["price"] * quantity

        orders.append({
            "name": item["name"],
            "price": item["price"],
            "quantity": quantity,
            "amount": amount
        })

        print(f"{item['name']} added to your order!")

    except ValueError:
        print("Please enter a valid number.")

# Generate Bill
if orders:
    print("\n" + "=" * 40)
    print("             CUSTOMER BILL")
    print("=" * 40)

    total = 0

    for order in orders:
        print(f"\n{order['name']}")
        print(f"{order['quantity']} x Rs.{order['price']} = Rs.{order['amount']}")
        total += order["amount"]

    print("-" * 40)
    print(f"TOTAL AMOUNT: Rs.{total}")
    print("=" * 40)
    print("       THANK YOU! VISIT AGAIN!")
    print("=" * 40)

else:
    print("\nNo items ordered. Thank you for visiting!")







