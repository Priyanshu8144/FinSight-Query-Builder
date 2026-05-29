import sqlite3

conn = sqlite3.connect("sample.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers(
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT,
    kyc_status TEXT
)
""")
customers = [
    ('Rahul Sharma', 'Delhi', 'Verified'),
    ('Priya Singh', 'Mumbai', 'Pending'),
    ('Amit Kumar', 'Bangalore', 'Verified'),
    ('Neha Verma', 'Pune', 'Verified'),
    ('Rohit Gupta', 'Chennai', 'Pending'),
    ('Sneha Reddy', 'Hyderabad', 'Verified'),
    ('Arjun Mehta', 'Delhi', 'Verified'),
    ('Kavya Nair', 'Kochi', 'Pending'),
    ('Vikram Patel', 'Ahmedabad', 'Verified'),
    ('Ananya Das', 'Kolkata', 'Verified')
]

cursor.executemany(
    "INSERT INTO customers(name, city, kyc_status) VALUES (?, ?, ?)",
    customers
)

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions(
    transaction_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    amount REAL,
    status TEXT,
    payment_mode TEXT
)
""")

transactions = [
    (1, 5000, 'SUCCESS', 'UPI'),
    (2, 1200, 'FAILED', 'CARD'),
    (3, 7500, 'SUCCESS', 'NETBANKING'),
    (4, 2000, 'SUCCESS', 'UPI'),
    (5, 850, 'FAILED', 'CARD'),
    (6, 15000, 'SUCCESS', 'UPI'),
    (7, 6700, 'SUCCESS', 'WALLET'),
    (8, 3000, 'PENDING', 'UPI'),
    (9, 9200, 'SUCCESS', 'CARD'),
    (10, 4500, 'SUCCESS', 'NETBANKING'),
    (1, 1800, 'SUCCESS', 'UPI'),
    (3, 25000, 'SUCCESS', 'CARD'),
    (5, 700, 'FAILED', 'UPI'),
    (7, 5400, 'SUCCESS', 'WALLET'),
    (9, 12500, 'SUCCESS', 'UPI')
]

cursor.executemany(
    """
    INSERT INTO transactions
    (customer_id, amount, status, payment_mode)
    VALUES (?, ?, ?, ?)
    """,
    transactions
)

cursor.execute("""
CREATE TABLE IF NOT EXISTS wallets(
    wallet_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    balance REAL
)
""")

wallets = [
    (1, 15000),
    (2, 4500),
    (3, 22000),
    (4, 8700),
    (5, 3100),
    (6, 45000),
    (7, 12000),
    (8, 6500),
    (9, 18500),
    (10, 9800)
]

cursor.executemany(
    """
    INSERT INTO wallets(customer_id, balance)
    VALUES (?, ?)
    """,
    wallets
)

cursor.execute("""
CREATE TABLE IF NOT EXISTS merchants(
    merchant_id INTEGER PRIMARY KEY,
    merchant_name TEXT,
    category TEXT
)
""")

merchants = [
    ('Amazon', 'E-Commerce'),
    ('Flipkart', 'E-Commerce'),
    ('Swiggy', 'Food Delivery'),
    ('Zomato', 'Food Delivery'),
    ('Myntra', 'Fashion'),
    ('BigBasket', 'Grocery'),
    ('BookMyShow', 'Entertainment'),
    ('Uber', 'Transport'),
    ('Ola', 'Transport'),
    ('Paytm Mall', 'E-Commerce')
]

cursor.executemany(
    """
    INSERT INTO merchants(merchant_name, category)
    VALUES (?, ?)
    """,
    merchants
)


conn.commit()

print("Database Created")