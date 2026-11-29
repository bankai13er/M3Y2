import sqlite3

conn = sqlite3.connect('online-shop.db')
cursor = conn.cursor()


conn.commit()

while True:
    print("\n1. Add product")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter your name: ")
        category = input("Enter your category: ")
        price = input("Enter your price: ")
        cursor.execute(
            "INSERT INTO products (name, category, price) VALUES (?, ?, ?)",
            (name, category, price)
        )

        print("\n2. Add customer")
        conn.commit()
        conn.close()
        break
    elif choice == "2":
        first_name = input("Enter your first name: ")
        last_name = input("Enter your last name: ")
        email = input("Enter your email: ")
        cursor.execute(
            "INSERT INTO customers (first_name, last_name, email) VALUES (?, ?, ?)",
            (first_name, last_name, email)
        )
        print("Add client")
        conn.commit()
        conn.close()
        break
    elif choice == "3":
        customer_id = int(input("Enter customer ID: "))
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity: "))
        order_id = input("Enter order ID: ")
        cursor.execute(
            "INSERT INTO products (customer_id, product_id, quantity) VALUES (?, ?, ?, ?)",
            (customer_id, product_id, quantity, order_id)
        )
        print("\n3. Add order")
        conn.commit()
        conn.close()
        break