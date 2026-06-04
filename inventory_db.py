import sqlite3
conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()
cursor.execute(
    """CREATE TABLE IF NOT EXISTS products(
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT,
    price REAL,
    quantity INTEGER)"""
)
conn.commit()
conn.close()

def add_product():
    product_name = input("Enter product name : ")
    price = float(input("Enter price : "))
    quantity = int(input("Enter quantity : "))
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO products(product_name,price,quantity) VALUES (?,?,?)",
        (product_name,price,quantity,)
        )
    conn.commit()
    conn.close()
    print("Product added successfully.")

def view_products():
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM products"
    )
    records = cursor.fetchall()
    for row in records:
        print(row)
    conn.close()

def search_product():
    product_name = input("Enter product name : ")
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM products WHERE product_name = ?",
        (product_name,)
    )   
    records = cursor.fetchall()
    for row in records:
        print(row)
    conn.close()

def update_product():
    product_id = int(input("Enter product ID : "))
    price = float(input("Enter new price : "))
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE products SET price = ? WHERE product_id = ?",
        (price,product_id,)
    )    
    conn.commit()
    conn.close()
    print("Update successful.")

def delete_product():
    product_id = int(input("Enter product ID : "))
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM products WHERE product_id = ?",
        (product_id,)
    )
    conn.commit()
    conn.close()
    print("Deletion successful.")

def add_stock():
    product_id = int(input("Enter product ID : "))
    new_quantity = int(input("Enter quantity to add"))
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE products SET quantity = quantity + ? WHERE product_id = ?",
        (new_quantity,product_id,)
    )
    conn.commit()
    conn.close()
    print("New quantity added successful.")

def remove_stock():
    product_id = int(input("Enter product ID : "))
    remove_quantity = int(input("Enter quantity to remove : "))   
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE products SET quantity = quantity - ? WHERE product_id = ?",
        (remove_quantity,product_id,)
    )   
    conn.commit()
    conn.close()
    print("Stock removed successfully.")

def low_stock_products():
    stock_limit = int(input("Enter stock limit : "))
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM products WHERE quantity < ?",
        (stock_limit,)
    )    
    records = cursor.fetchall()
    for row in records:
        print(row)
    conn.close()

def count_products():
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT COUNT(*) FROM products"
    )
    count = cursor.fetchone()
    print("Total products -> ",count[0])
    conn.close()

while True:
    print("1. Add product.")
    print("2. View products. ")
    print("3. Search product.")
    print("4. Update product.")
    print("5. Delete Product.")
    print("6. Add stock.")
    print("7. Remove stock.")
    print("8. Low stock products.")
    print("9. Count products.")
    print("10. Exit.")

    choice = int(input("Enter your choice (1-10) : "))

    if(choice == 1):
        add_product()
    elif(choice == 2):
        view_products()
    elif(choice == 3):
        search_product()
    elif(choice == 4):
        update_product()
    elif(choice == 5):
        delete_product()
    elif(choice == 6):
        add_stock()
    elif(choice == 7):
        remove_stock()
    elif(choice == 8):
        low_stock_products()
    elif(choice == 9):
        count_products()
    elif(choice == 10):
        print("Exiting...")
        break
    else:
        print("Invalid choice!")