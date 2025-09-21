# flipkart_clone.py

products = {
    1: {"name": "iPhone 15", "price": 79999},
    2: {"name": "Samsung Galaxy S24", "price": 69999},
    3: {"name": "Redmi Note 13 Pro", "price": 21999}
}

cart = []

def show_products():
    print("\n--- Product List ---")
    for pid, p in products.items():
        print(f"{pid}. {p['name']} - ₹{p['price']}")

def add_to_cart():
    pid = int(input("Enter Product ID to add to cart: "))
    if pid in products:
        cart.append(products[pid])
        print(f"✅ {products[pid]['name']} added to cart.")
    else:
        print("❌ Invalid Product ID")

def view_cart():
    print("\n--- Your Cart ---")
    total = 0
    for item in cart:
        print(f"{item['name']} - ₹{item['price']}")
        total += item['price']
    print(f"Total: ₹{total}")

def main():
    while True:
        print("\n1. Show Products\n2. Add to Cart\n3. View Cart\n4. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            show_products()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            view_cart()
        elif choice == "4":
            print("Thanks for shopping with us!")
            break
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    main()

