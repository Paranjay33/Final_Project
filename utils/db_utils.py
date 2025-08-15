import sqlite3
from datetime import datetime
import os
import pandas as pd

DB_PATH = "db/restaurant.db"

def init_db():
    """Initialize database with menu and order tables"""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Menu table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            price REAL NOT NULL,
            gst REAL DEFAULT 5.0
        )
    """)

    # Orders table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_type TEXT NOT NULL,
            items TEXT NOT NULL,
            subtotal REAL NOT NULL,
            gst REAL,
            discount REAL,
            total REAL NOT NULL,
            payment_method TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_menu_item(name, category, price, gst=5.0):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT INTO menu (name, category, price, gst) VALUES (?, ?, ?, ?)",
                (name, category, price, gst))
    conn.commit()
    conn.close()


def get_menu_items():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT * FROM menu")
    rows = cur.fetchall()
    conn.close()
    return rows


def remove_menu_item(item_id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM menu WHERE id=?", (item_id,))
    conn.commit()
    conn.close()


def save_order(order_type, items, subtotal, gst, discount, total, payment_method):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO orders (order_type, items, subtotal, gst, discount, total, payment_method, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (order_type, items, subtotal, gst, discount, total, payment_method, datetime.now().isoformat()))
    conn.commit()
    conn.close()


def get_sales_report():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT * FROM orders ORDER BY timestamp DESC")
    rows = cur.fetchall()
    conn.close()
    return rows


def load_menu_from_csv():
    """Load menu items from CSV only if DB is empty"""
    csv_path = "data/menu.csv"
    if os.path.exists(csv_path) and not get_menu_items():
        df = pd.read_csv(csv_path)
        for _, row in df.iterrows():
            add_menu_item(row["name"], row["category"], row["price"], row["gst"])
        print("✅ Menu loaded from CSV.")
