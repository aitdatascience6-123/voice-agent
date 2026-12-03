
# =================================
#       BAKERY MANAGEMENT SYSTEM
# =================================

bakery_items = {
    1: {"name": "Chocolate Cake", "price": 1200},
    2: {"name": "Vanilla Cake", "price": 1000},
    3: {"name": "Cupcake", "price": 150},
    4: {"name": "Donut", "price": 120},
    5: {"name": "Chocolate Cookies", "price": 250},
    6: {"name": "Brownies", "price": 200},
    7: {"name": "Bread", "price": 100},
    8: {"name": "Croissant", "price": 180},
    9: {"name": "Pizza Slice", "price": 300},
    10: {"name": "Sandwich", "price": 250}
}

cart = []

while True:

    print("\n================================")
    print("       SWEET BAKERY SYSTEM")
    print("================================")
    print("1. Display Bakery Items")
    print("2. Add Item to Cart")
    print("3. View Cart")
    print("4. Generate Bill")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\n------- BAKERY MENU -------")

        for number, item in bakery_items.items():
            print(f"{number}. {item['name']} - Rs. {item['price']}")

    elif choice == "2":

        print("\n------- AVAILABLE ITEMS -------")

        for number, item in bakery_items.items():
            print(f"{number}. {item['name']} - Rs. {item['price']}")

        try:
            item_number = int(input("\nEnter item number: "))

            if item_number in bakery_items:

                quantity = int(input("Enter quantity: "))

                if quantity > 0:
                    selected_item = bakery_items[item_number]

                    cart.append({
                        "name": selected_item["name"],
                        "price": selected_item["price"],
                        "quantity": quantity
                    })

                    print("Item added to cart successfully!")

                else:
                    print("Quantity must be greater than zero.")

            else:
                print("Invalid item number!")

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "3":

        print("\n------- YOUR CART -------")

        if not cart:
            print("Your cart is empty.")

        else:
            for item in cart:
                subtotal = item["price"] * item["quantity"]

                print(
                    f"{item['name']} x {item['quantity']} "
                    f"= Rs. {subtotal}"
                )

    elif choice == "4":

        print("\n========== FINAL RECEIPT ==========")

        if not cart:
            print("Your cart is empty.")

        else:
            total = 0

            for item in cart:
                subtotal = item["price"] * item["quantity"]
                total += subtotal

                print(f"{item['name']} x {item['quantity']} = Rs. {subtotal}")

            print("-----------------------------------")
            print(f"Total Amount: Rs. {total}")
            print("Thank you for shopping with us!")
            print("===================================")

            cart.clear()

    elif choice == "5":

        print("Thank you for visiting Sweet Bakery!")
        break

    else:
        print("Invalid choice! Please try again.")
