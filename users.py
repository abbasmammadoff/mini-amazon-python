from storage import load_json, save_json
from products import all_products, search_products, admin_product_add, admin_product_delete
from cart import add_to_cart, remove_from_cart, view_cart
from orders import checkout, view_order_history


USERS_FILE = "users.json"


def user_shopping_menu(username):
    while True:
        print("MINI-AMAZON\nWelcome to Shopping Menu")
        print("1. List all products")
        print("2. Search products")
        print("3. Add product to cart")
        print("4. View cart")
        print("5. Remove product from cart")
        print("6. Checkout")
        print("7. View order history")
        print("8. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            all_products()

        elif choice == "2":
            search_products()

        elif choice == "3":
            product_id = input("Product ID: ").strip()
            qty_input = input("Quantity: ").strip()

            if not qty_input.isdigit():
                print("Quantity must be a number.")
                continue

            qty = int(qty_input)

            if qty <= 0:
                print("Quantity must be greater than zero.")
                continue

            add_to_cart(username, product_id, qty)

        elif choice == "4":
            view_cart(username)

        elif choice == "5":
            product_id = input("Product ID to remove: ").strip()
            remove_from_cart(username, product_id)

        elif choice == "6":
            checkout(username)

        elif choice == "7":
            view_order_history(username)
        elif choice == "8":
            print("Thank you for your time!\nGoodbye!")
            return
        else:
            print("Please enter a valid choice.")
            continue

def admin_edit_menu():
    while True:
        print("MINI-AMAZON\nADMIN MENU")
        print("1. List all available products")
        print("2. Add new product")
        print("3. Delete product")
        print("4. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            all_products()
        elif choice == "2":
            admin_product_add()
        elif choice == "3":
            admin_product_delete()
        elif choice == "4":
            print("Thank you for your time!\nGoodbye!")
            return
        else:
            print("Please enter a valid choice.")
            continue
