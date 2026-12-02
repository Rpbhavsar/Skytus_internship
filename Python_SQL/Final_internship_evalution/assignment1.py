import sqlite3

conn = sqlite3.connect("Mess_Management.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

# 1. CREATE TABLES
cursor.execute("""
CREATE TABLE IF NOT EXISTS residents (
    resident_id INTEGER PRIMARY KEY,
    resident_name TEXT NOT NULL,
    room_no TEXT,
    phone TEXT,
    status TEXT DEFAULT 'Active'
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS staff (
    staff_id INTEGER PRIMARY KEY,
    staff_name TEXT NOT NULL,
    role TEXT,
    phone TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS meal_types (
    meal_type_id INTEGER PRIMARY KEY,
    meal_name TEXT NOT NULL UNIQUE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS menu_items (
    item_id INTEGER PRIMARY KEY,
    item_name TEXT NOT NULL,
    category TEXT,
    price REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS meal_sessions (
    session_id INTEGER PRIMARY KEY,
    meal_type_id INTEGER NOT NULL,
    staff_id INTEGER,
    session_date TEXT NOT NULL,
    FOREIGN KEY (meal_type_id) REFERENCES meal_types(meal_type_id),
    FOREIGN KEY (staff_id) REFERENCES staff(staff_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS session_menu (
    session_id INTEGER,
    item_id INTEGER,
    quantity INTEGER DEFAULT 1,
    PRIMARY KEY (session_id, item_id),
    FOREIGN KEY (session_id) REFERENCES meal_sessions(session_id),
    FOREIGN KEY (item_id) REFERENCES menu_items(item_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    attendance_id INTEGER PRIMARY KEY,
    resident_id INTEGER NOT NULL,
    session_id INTEGER NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('Taken', 'Skipped')),
    FOREIGN KEY (resident_id) REFERENCES residents(resident_id),
    FOREIGN KEY (session_id) REFERENCES meal_sessions(session_id),
    UNIQUE (resident_id, session_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS monthly_bills (
    bill_id INTEGER PRIMARY KEY,
    resident_id INTEGER NOT NULL,
    bill_month TEXT NOT NULL,
    total_amount REAL NOT NULL,
    FOREIGN KEY (resident_id) REFERENCES residents(resident_id),
    UNIQUE (resident_id, bill_month)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS payments (
    payment_id INTEGER PRIMARY KEY,
    bill_id INTEGER NOT NULL,
    payment_date TEXT NOT NULL,
    amount REAL NOT NULL,
    FOREIGN KEY (bill_id) REFERENCES monthly_bills(bill_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS inventory_items (
    inventory_item_id INTEGER PRIMARY KEY,
    item_name TEXT NOT NULL,
    unit TEXT,
    current_stock REAL NOT NULL,
    reorder_level REAL NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS inventory_transactions (
    transaction_id INTEGER PRIMARY KEY,
    inventory_item_id INTEGER NOT NULL,
    staff_id INTEGER,
    transaction_type TEXT NOT NULL CHECK(transaction_type IN ('IN', 'OUT')),
    quantity REAL NOT NULL,
    transaction_date TEXT NOT NULL,
    FOREIGN KEY (inventory_item_id) REFERENCES inventory_items(inventory_item_id),
    FOREIGN KEY (staff_id) REFERENCES staff(staff_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS feedback (
    feedback_id INTEGER PRIMARY KEY,
    resident_id INTEGER NOT NULL,
    session_id INTEGER NOT NULL,
    rating INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5),
    comments TEXT,
    FOREIGN KEY (resident_id) REFERENCES residents(resident_id),
    FOREIGN KEY (session_id) REFERENCES meal_sessions(session_id)
)
""")

# 2. INSERT SAMPLE DATA

residents = [
    (1, "Ronit", "A-101", "9876500001", "Active"),
    (2, "Amit", "A-102", "9876500002", "Active"),
    (3, "Hem", "A-103", "9876500003", "Active"),
    (4, "Rohit", "B-201", "9876500004", "Active"),
    (5, "Karan", "B-202", "9876500005", "Inactive"),
    (6, "Neha", "B-203", "9876500006", "Active")
]

cursor.executemany("""
INSERT OR IGNORE INTO residents VALUES (?, ?, ?, ?, ?)
""", residents)

staff = [
    (1, "Mahesh", "Head Cook", "9876510001"),
    (2, "Suresh", "Assistant Cook", "9876510002"),
    (3, "Ramesh", "Store Manager", "9876510003")
]

cursor.executemany("""
INSERT OR IGNORE INTO staff VALUES (?, ?, ?, ?)
""", staff)

meal_types = [
    (1, "Breakfast"),
    (2, "Lunch"),
    (3, "Dinner")
]

cursor.executemany("""
INSERT OR IGNORE INTO meal_types VALUES (?, ?)
""", meal_types)

menu_items = [
    (1, "Poha", "Breakfast", 30),
    (2, "Tea", "Beverage", 10),
    (3, "Roti", "Main Course", 8),
    (4, "Dal", "Main Course", 35),
    (5, "Rice", "Main Course", 25),
    (6, "Paneer Curry", "Main Course", 70),
    (7, "Khichdi", "Dinner", 45),
    (8, "Salad", "Side Dish", 20),
    (9, "Upma", "Breakfast", 30),
    (10, "Curd", "Side Dish", 15)
]

cursor.executemany("""
INSERT OR IGNORE INTO menu_items VALUES (?, ?, ?, ?)
""", menu_items)

meal_sessions = [
    (1, 1, 1, "2026-12-01"),
    (2, 2, 1, "2026-12-01"),
    (3, 3, 2, "2026-12-01"),
    (4, 1, 1, "2026-12-02"),
    (5, 2, 1, "2026-12-02"),
    (6, 3, 2, "2026-12-02")
]

cursor.executemany("""
INSERT OR IGNORE INTO meal_sessions VALUES (?, ?, ?, ?)
""", meal_sessions)

session_menu = [
    (1, 1, 1), (1, 2, 1),
    (2, 3, 2), (2, 4, 1), (2, 5, 1),
    (3, 6, 1), (3, 8, 1),
    (4, 9, 1), (4, 2, 1),
    (5, 3, 2), (5, 4, 1), (5, 5, 1),
    (6, 7, 1), (6, 10, 1)
]

cursor.executemany("""
INSERT OR IGNORE INTO session_menu VALUES (?, ?, ?)
""", session_menu)

attendance = [
    (1, 1, 1, "Taken"), (2, 1, 2, "Taken"), (3, 1, 3, "Taken"),
    (4, 1, 4, "Taken"), (5, 1, 5, "Taken"), (6, 1, 6, "Taken"),
    (7, 2, 1, "Taken"), (8, 2, 2, "Taken"), (9, 2, 3, "Skipped"),
    (10, 2, 4, "Taken"), (11, 2, 5, "Taken"), (12, 2, 6, "Skipped"),
    (13, 3, 1, "Taken"), (14, 3, 2, "Skipped"), (15, 3, 3, "Taken"),
    (16, 3, 4, "Skipped"), (17, 3, 5, "Taken"), (18, 3, 6, "Skipped"),
    (19, 4, 1, "Skipped"), (20, 4, 2, "Taken"), (21, 4, 3, "Skipped"),
    (22, 4, 4, "Taken"), (23, 4, 5, "Skipped"), (24, 4, 6, "Taken"),
    (25, 5, 1, "Taken"), (26, 5, 2, "Taken"), (27, 5, 3, "Taken"),
    (28, 5, 4, "Taken"), (29, 5, 5, "Taken"), (30, 5, 6, "Taken")
]

cursor.executemany("""
INSERT OR IGNORE INTO attendance VALUES (?, ?, ?, ?)
""", attendance)

monthly_bills = [
    (1, 1, "2026-12", 3000),
    (2, 2, "2026-12", 3000),
    (3, 3, "2026-12", 3000),
    (4, 4, "2026-12", 3000),
    (5, 5, "2026-12", 3000),
    (6, 6, "2026-12", 3000)
]

cursor.executemany("""
INSERT OR IGNORE INTO monthly_bills VALUES (?, ?, ?, ?)
""", monthly_bills)

payments = [
    (1, 1, "2026-12-01", 3000),
    (2, 2, "2026-12-01", 1500),
    (3, 3, "2026-12-02", 1000),
    (4, 4, "2026-12-02", 3000),
    (5, 5, "2026-12-02", 500),
    (6, 6, "2026-12-02", 3000)
]

cursor.executemany("""
INSERT OR IGNORE INTO payments VALUES (?, ?, ?, ?)
""", payments)

inventory_items = [
    (1, "Rice", "kg", 20, 10),
    (2, "Wheat Flour", "kg", 8, 10),
    (3, "Cooking Oil", "litre", 5, 8),
    (4, "Dal", "kg", 15, 5),
    (5, "Sugar", "kg", 3, 5),
    (6, "Salt", "kg", 12, 4)
]

cursor.executemany("""
INSERT OR IGNORE INTO inventory_items VALUES (?, ?, ?, ?, ?)
""", inventory_items)

inventory_transactions = [
    (1, 1, 3, "IN", 30, "2026-12-01"),
    (2, 1, 3, "OUT", 10, "2026-12-02"),
    (3, 2, 3, "IN", 20, "2026-12-01"),
    (4, 2, 3, "OUT", 12, "2026-12-02"),
    (5, 3, 3, "IN", 10, "2026-12-01"),
    (6, 3, 3, "OUT", 5, "2026-12-02"),
    (7, 4, 3, "IN", 20, "2026-12-01"),
    (8, 4, 3, "OUT", 5, "2026-12-02"),
    (9, 5, 3, "IN", 5, "2026-12-01"),
    (10, 5, 3, "OUT", 2, "2026-12-02"),
    (11, 6, 3, "IN", 15, "2026-12-01"),
    (12, 6, 3, "OUT", 3, "2026-12-02")
]

cursor.executemany("""
INSERT OR IGNORE INTO inventory_transactions
VALUES (?, ?, ?, ?, ?, ?)
""", inventory_transactions)

feedback = [
    (1, 1, 1, 5, "Good breakfast"),
    (2, 2, 2, 4, "Good lunch"),
    (3, 3, 3, 3, "Average dinner"),
    (4, 4, 1, 4, "Nice food"),
    (5, 5, 2, 2, "Needs improvement"),
    (6, 6, 3, 5, "Excellent"),
    (7, 1, 4, 4, "Good"),
    (8, 2, 5, 5, "Very tasty"),
    (9, 3, 6, 3, "Average"),
    (10, 4, 5, 4, "Good lunch")
]

cursor.executemany("""
INSERT OR IGNORE INTO feedback VALUES (?, ?, ?, ?, ?)
""", feedback)

conn.commit()

# 3. FIFTEEN BUSINESS QUERIES

# 1. Display all active residents
print("\n=== 1. Active Residents ===")

cursor.execute("""
SELECT resident_id, resident_name, room_no
FROM residents
WHERE status = 'Active'
""")

for row in cursor.fetchall():
    print(row)


# 2. Display menu for a particular date and meal
print("\n=== 2. Menu for a Particular Date and Meal ===")

cursor.execute("""
SELECT ms.session_date, mt.meal_name, mi.item_name
FROM meal_sessions ms
JOIN meal_types mt ON ms.meal_type_id = mt.meal_type_id
JOIN session_menu sm ON ms.session_id = sm.session_id
JOIN menu_items mi ON sm.item_id = mi.item_id
WHERE ms.session_date = '2026-12-01'
AND mt.meal_name = 'Lunch'
""")

for row in cursor.fetchall():
    print(row)


# 3. Count meals taken and skipped by residents
print("\n=== 3. Meals Taken and Skipped ===")

cursor.execute("""
SELECT r.resident_name,
       SUM(CASE WHEN a.status = 'Taken' THEN 1 ELSE 0 END),
       SUM(CASE WHEN a.status = 'Skipped' THEN 1 ELSE 0 END)
FROM residents r
LEFT JOIN attendance a ON r.resident_id = a.resident_id
GROUP BY r.resident_id, r.resident_name
""")

for row in cursor.fetchall():
    print(row)


# 4. Resident-wise monthly attendance
print("\n=== 4. Monthly Resident Attendance ===")

cursor.execute("""
SELECT r.resident_name, COUNT(a.attendance_id)
FROM residents r
JOIN attendance a ON r.resident_id = a.resident_id
JOIN meal_sessions ms ON a.session_id = ms.session_id
WHERE a.status = 'Taken'
AND strftime('%Y-%m', ms.session_date) = '2026-12'
GROUP BY r.resident_id, r.resident_name
ORDER BY COUNT(a.attendance_id) DESC
""")

for row in cursor.fetchall():
    print(row)


# 5. Find residents taking fewer than five meals
print("\n=== 5. Residents Taking Fewer Than Five Meals ===")

cursor.execute("""
SELECT r.resident_name, COUNT(ms.session_id)
FROM residents r
LEFT JOIN attendance a
    ON r.resident_id = a.resident_id
    AND a.status = 'Taken'
LEFT JOIN meal_sessions ms
    ON a.session_id = ms.session_id
    AND strftime('%Y-%m', ms.session_date) = '2026-12'
GROUP BY r.resident_id, r.resident_name
HAVING COUNT(ms.session_id) < 5
""")

for row in cursor.fetchall():
    print(row)


# 6. Find pending mess bill balances
print("\n=== 6. Pending Mess Bill Balances ===")

cursor.execute("""
SELECT r.resident_name,
       b.total_amount,
       COALESCE(SUM(p.amount), 0),
       b.total_amount - COALESCE(SUM(p.amount), 0)
FROM monthly_bills b
JOIN residents r ON b.resident_id = r.resident_id
LEFT JOIN payments p ON b.bill_id = p.bill_id
GROUP BY b.bill_id, r.resident_name, b.total_amount
HAVING b.total_amount - COALESCE(SUM(p.amount), 0) > 0
""")

for row in cursor.fetchall():
    print(row)


# 7. Calculate monthly payment collection
print("\n=== 7. Monthly Payment Collection ===")

cursor.execute("""
SELECT strftime('%Y-%m', payment_date), SUM(amount)
FROM payments
GROUP BY strftime('%Y-%m', payment_date)
ORDER BY strftime('%Y-%m', payment_date)
""")

for row in cursor.fetchall():
    print(row)


# 8. Display resident payment history
print("\n=== 8. Resident Payment History ===")

cursor.execute("""
SELECT r.resident_name, b.bill_month, p.payment_date, p.amount
FROM residents r
JOIN monthly_bills b ON r.resident_id = b.resident_id
JOIN payments p ON b.bill_id = p.bill_id
ORDER BY r.resident_name, p.payment_date
""")

for row in cursor.fetchall():
    print(row)


# 9. Find inventory items below reorder level
print("\n=== 9. Inventory Reorder Alert ===")

cursor.execute("""
SELECT item_name, current_stock, reorder_level
FROM inventory_items
WHERE current_stock <= reorder_level
""")

for row in cursor.fetchall():
    print(row)


# 10. Calculate stock received and used
print("\n=== 10. Stock Received and Used ===")

cursor.execute("""
SELECT i.item_name,
       SUM(CASE WHEN t.transaction_type = 'IN' THEN t.quantity ELSE 0 END),
       SUM(CASE WHEN t.transaction_type = 'OUT' THEN t.quantity ELSE 0 END)
FROM inventory_items i
LEFT JOIN inventory_transactions t
ON i.inventory_item_id = t.inventory_item_id
GROUP BY i.inventory_item_id, i.item_name
""")

for row in cursor.fetchall():
    print(row)


# 11. Find the most popular meal type
print("\n=== 11. Most Popular Meal Type ===")

cursor.execute("""
SELECT mt.meal_name, COUNT(a.attendance_id)
FROM meal_types mt
JOIN meal_sessions ms ON mt.meal_type_id = ms.meal_type_id
JOIN attendance a ON ms.session_id = a.session_id
WHERE a.status = 'Taken'
GROUP BY mt.meal_type_id, mt.meal_name
ORDER BY COUNT(a.attendance_id) DESC
""")

for row in cursor.fetchall():
    print(row)


# 12. Find the most-served food items
print("\n=== 12. Most Served Food Items ===")

cursor.execute("""
SELECT mi.item_name, COUNT(a.attendance_id)
FROM menu_items mi
JOIN session_menu sm ON mi.item_id = sm.item_id
JOIN attendance a ON sm.session_id = a.session_id
WHERE a.status = 'Taken'
GROUP BY mi.item_id, mi.item_name
ORDER BY COUNT(a.attendance_id) DESC
""")

for row in cursor.fetchall():
    print(row)


# 13. Calculate average feedback rating
print("\n=== 13. Average Meal Feedback ===")

cursor.execute("""
SELECT mt.meal_name, ROUND(AVG(f.rating), 2)
FROM feedback f
JOIN meal_sessions ms ON f.session_id = ms.session_id
JOIN meal_types mt ON ms.meal_type_id = mt.meal_type_id
GROUP BY mt.meal_type_id, mt.meal_name
ORDER BY AVG(f.rating) DESC
""")

for row in cursor.fetchall():
    print(row)


# 14. Calculate staff preparation workload
print("\n=== 14. Staff Preparation Workload ===")

cursor.execute("""
SELECT s.staff_name, COUNT(ms.session_id)
FROM staff s
LEFT JOIN meal_sessions ms ON s.staff_id = ms.staff_id
GROUP BY s.staff_id, s.staff_name
ORDER BY COUNT(ms.session_id) DESC
""")

for row in cursor.fetchall():
    print(row)


# 15. Find residents who skipped lunch on a particular date
print("\n=== 15. Residents Who Skipped Lunch ===")

cursor.execute("""
SELECT r.resident_name, ms.session_date, mt.meal_name
FROM attendance a
JOIN residents r ON a.resident_id = r.resident_id
JOIN meal_sessions ms ON a.session_id = ms.session_id
JOIN meal_types mt ON ms.meal_type_id = mt.meal_type_id
WHERE a.status = 'Skipped'
AND mt.meal_name = 'Lunch'
AND ms.session_date = '2026-12-01'
""")

for row in cursor.fetchall():
    print(row)


# 4. QUERY OPTIMIZATION - BEFORE INDEXING

def show_query_plan(title, query, parameters=()):
    print("\n" + title)

    cursor.execute(
        "EXPLAIN QUERY PLAN " + query,
        parameters
    )

    for row in cursor.fetchall():
        print(row)


attendance_query = """
SELECT resident_id
FROM attendance
WHERE session_id = ? AND status = ?
"""

payment_query = """
SELECT payment_id, amount
FROM payments
WHERE payment_date BETWEEN ? AND ?
"""

inventory_query = """
SELECT quantity, transaction_type
FROM inventory_transactions
WHERE inventory_item_id = ?
AND transaction_date BETWEEN ? AND ?
"""

print("\n=== 16. QUERY OPTIMIZATION ===")

show_query_plan(
    "Attendance Query - Before Index",
    attendance_query,
    (2, "Taken")
)

show_query_plan(
    "Payment Query - Before Index",
    payment_query,
    ("2026-12-01", "2026-12-31")
)

show_query_plan(
    "Inventory Query - Before Index",
    inventory_query,
    (1, "2026-12-01", "2026-12-31")
)

# 5. CREATE INDEXES


print("\n=== Creating Indexes ===")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_attendance_session_status
ON attendance(session_id, status)
""")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_payments_payment_date
ON payments(payment_date)
""")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_inventory_item_date
ON inventory_transactions(inventory_item_id, transaction_date)
""")

conn.commit()


# 6. QUERY OPTIMIZATION - AFTER INDEXING

show_query_plan(
    "Attendance Query - After Index",
    attendance_query,
    (2, "Taken")
)

show_query_plan(
    "Payment Query - After Index",
    payment_query,
    ("2026-12-01", "2026-12-31")
)

show_query_plan(
    "Inventory Query - After Index",
    inventory_query,
    (1, "2026-12-01", "2026-12-31")
)


conn.close()

print("\nMess Management Database Operations Completed!")