import sqlite3

conn = sqlite3.connect("SalesDB/sales.db")
cursor = conn.cursor()

# 1. DROP the table if it exists so old/duplicate data is wiped clean
cursor.execute("DROP TABLE IF EXISTS orders")

# 2. Recreate the clean table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    total REAL NOT NULL
)
""")

# 3. Insert the fresh, single set of records
cursor.execute("""
INSERT INTO orders (customer_name, product_name, quantity, price, total) VALUES
("John Doe", "Laptop", 1, 1000.00, 1000.00),
("Jane Smith", "Smartphone", 2, 500.00, 1000.00),
("Bob Johnson", "Tablet", 3, 200.00, 600.00)
""")

conn.commit()
conn.close()
print("Database initialized successfully with clean data!")