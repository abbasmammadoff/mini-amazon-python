from storage import load_json, save_json

PRODUCTS_FILE = "products.json"

def all_products():
    products = load_json(PRODUCTS_FILE, [])

    print("All available products:")
    if not products:
        print("///////////////////\n"
              "No products found.\n"
              "///////////////////")
        return

    for product in products:
        print(f"//////////////////////////////////////////////\n"
              f"ID:{product['product_id']} | {product['name']} "
              f"| €{product['price']} | Stock: {product['stock']}\n"
              f"//////////////////////////////////////////////\n")

def search_products():
    products = load_json(PRODUCTS_FILE, [])
    p_name = input("Enter product name: ").strip().lower()

    found = False
    for product in products:
        if p_name in product["name"].lower():
            print(f"ID:{product['product_id']} | {product['name']} | "
                  f"€{product['price']} | Stock: {product['stock']}")
            found = True

    if not found:
        print("////////////////////////\n"
              "No such product found./n"
              "///////////////////////")

def admin_product_add():
    products = load_json(PRODUCTS_FILE, [])

    product_id = input("Enter product id: ").strip()
    for product in products:
        if product["product_id"] == product_id:
            print("Product ID already exists.\nEnter unique product ID.")
            return

    name = input("Enter product name: ").strip()
    try:
        price = float(input("Enter product price: "))
        stock = int(input("Enter product stock: "))
    except ValueError:
        print("/////////////\nInvalid input.\n/////////////")
        return

    products.append({
        "product_id": product_id,
        "name": name,
        "price": price,
        "stock": stock})

    save_json(PRODUCTS_FILE, products)
    print("/////////////\nProduct added successfully.\n/////////////")


def admin_product_delete():
    products = load_json(PRODUCTS_FILE, [])
    product_id = input("Enter product id: ").strip()

    for product in products:
        if product["product_id"] == product_id:
            products.remove(product)
            save_json(PRODUCTS_FILE, products)
            print("//////////////////\n"
                  "Product deleted\n"
                  "//////////////////")
            return

    print("////////////////////\n"
          "Product not found.\n"
          "////////////////////")


def get_product_by_id(product_id):
    products = load_json(PRODUCTS_FILE, [])
    for product in products:
        if product["product_id"] == product_id:
            return product
    return None


def update_product_stock(product_id, change):
    products = load_json(PRODUCTS_FILE, [])
    for product in products:
        if product["product_id"] == product_id:
            product["stock"] += change
            save_json(PRODUCTS_FILE, products)
            return
