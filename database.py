

import sqlite3

def create_connection():
    conn = sqlite3.connect("cafe.db")
    return conn



def create_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_name TEXT,
        phone TEXT,
        food_items TEXT,
        total_price REAL
    )
    """)

    # Check existing columns
    cursor.execute("PRAGMA table_info(orders)")
    columns = [column[1] for column in cursor.fetchall()]

    # Add missing phone column
    if "phone" not in columns:
        cursor.execute("ALTER TABLE orders ADD COLUMN phone TEXT")

    # Add missing food_items column
    if "food_items" not in columns:
        cursor.execute("ALTER TABLE orders ADD COLUMN food_items TEXT")

    conn.commit()
    conn.close()



def save_order(name, phone, food_items, total):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO orders
    (customer_name, phone, food_items, total_price)
    VALUES (?, ?, ?, ?)
    """, (name, phone, food_items, total))

    conn.commit()
    conn.close()



def show_orders():

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders")

    data = cursor.fetchall()

    conn.close()

    return data
