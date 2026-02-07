from storage import load_json, save_json
from cart import get_cart, save_cart
from products import get_product_by_id, update_product_stock
from datetime import datetime

ORDERS_FILE = "orders.json"


def checkout(username):
    cart = get_cart(username)

    if not cart:
        print("Empty cart.")
        return

    # Revalidate stock
    for item in cart:
        product = get_product_by_id(item["product_id"])
        if not product or item["quantity"] > product["stock"]:
            print(f"Stock issue with {item['name']}. Checkout cancelled.")
            return

    # Deduct stock
    for item in cart:
        update_product_stock(
            item["product_id"],
            -item["quantity"]
        )

    orders = load_json(ORDERS_FILE, [])

    order_id = f"O{len(orders)+1:04d}"
    total = sum(item["unit_price"] * item["quantity"] for item in cart)

    order = {
        "order_id": order_id,
        "username": username,
        "items": cart,
        "total": total,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    orders.append(order)
    save_json(ORDERS_FILE, orders)

    # Clear cart
    save_cart(username, [])

    print("Checkout successful.")
    print(f"Order ID: {order_id}")
    print(f"Total paid: €{total}")


def view_order_history(username):
    orders = load_json(ORDERS_FILE, [])

    user_orders = [o for o in orders if o["username"] == username]

    if not user_orders:
        print("No orders found.")
        return

    print("\nORDER HISTORY")
    for order in user_orders:
        print(f"\nOrder ID: {order['order_id']} | {order['timestamp']}")
        for item in order["items"]:
            print(f"- {item['name']} x{item['quantity']} (€{item['unit_price']})")
        print(f"Total: €{order['total']}")
