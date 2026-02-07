from storage import load_json, save_json
from products import get_product_by_id, update_product_stock

CART_FILE = "carts.json"


def get_cart(username):
    carts = load_json(CART_FILE, {})

    if not isinstance(carts, dict):
        carts = {}

    if username not in carts:
        carts[username] = []
        save_json(CART_FILE, carts)

    return carts[username]



def save_cart(username, cart):
    carts = load_json(CART_FILE, {})
    carts[username] = cart
    save_json(CART_FILE, carts)


def add_to_cart(username, product_id, quantity):
    if quantity <= 0:
        print("///////////////////////////////////\n"
              "Quantity must be greater than zero.\n"
              "//////////////////////////////////")
        return

    product = get_product_by_id(product_id)
    if not product:
        print("//////////////////\n"
              "Product not found.\n"
              "/////////////////")
        return

    if quantity > product["stock"]:
        print("///////////////////////////\n"
              "Not enough stock available.\n"
              "///////////////////////////")
        return

    cart = get_cart(username)

    for item in cart:
        if item["product_id"] == product_id:
            if item["quantity"] + quantity > product["stock"]:
                print("///////////////////////////\n"
                      "Not enough stock available.\n"
                      "//////////////////////////")
                return
            item["quantity"] += quantity
            save_cart(username, cart)
            print("//////////////\n"
                  "Cart updated.\n"
                  "//////////////")
            return

    cart.append({
        "product_id": product_id,
        "name": product["name"],
        "unit_price": product["price"],
        "quantity": quantity
    })

    save_cart(username, cart)
    print("////////////////////\n"
          "Item added to cart.\n"
          "///////////////////")


def remove_from_cart(username, product_id):
    cart = get_cart(username)

    for item in cart:
        if item["product_id"] == product_id:
            cart.remove(item)
            save_cart(username, cart)
            print("////////////////////////\n"
                  "Item removed from cart.\n"
                  "////////////////////////")
            return

    print("////////////////////////\n"
          "Item not found in cart.\n"
          "///////////////////////")


def view_cart(username):
    cart = get_cart(username)

    if not cart:
        print("///////////////////\n"
              "Your cart is empty.\n"
              "//////////////////")
        return

    total = 0
    print("\nYOUR CART")
    for item in cart:
        subtotal = item["unit_price"] * item["quantity"]
        total += subtotal
        print(f"{item['name']} | Quantity: {item['quantity']} | "
              f"€{item['unit_price']} | Subtotal: €{subtotal}")

    print(f"Total: €{total}")
