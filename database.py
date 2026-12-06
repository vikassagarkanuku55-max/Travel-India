
import sqlite3
import bcrypt

DB_NAME = "travel_india.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            destination TEXT NOT NULL,
            persons INTEGER NOT NULL,
            travel_date TEXT NOT NULL,
            total_amount REAL NOT NULL,
            booking_status TEXT DEFAULT 'Pending'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_admin INTEGER DEFAULT 0
        )
    """)

    # Add is_admin to existing databases if missing
    cursor.execute("PRAGMA table_info(users)")
    columns = [row[1] for row in cursor.fetchall()]

    if "is_admin" not in columns:
        cursor.execute(
            "ALTER TABLE users ADD COLUMN is_admin INTEGER DEFAULT 0"
        )

    # Assign admin permission to the configured admin account
    admin_emails = [
        "vikassagarkanuku55@gmail.com",
        "vikassagarkanuku18@gmail.com"
    ]

    for email in admin_emails:
        cursor.execute(
            "UPDATE users SET is_admin = 1 WHERE LOWER(email) = ?",
            (email,)
        )

    conn.commit()
    conn.close()

def save_booking(customer_name, email, phone, destination,
                 persons, travel_date, total_amount):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO bookings (
            customer_name, email, phone, destination,
            persons, travel_date, total_amount
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (customer_name, email, phone, destination,
          persons, travel_date, total_amount))

    conn.commit()
    booking_id = cursor.lastrowid
    conn.close()
    return booking_id

def get_all_bookings():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM bookings")
    bookings = cursor.fetchall()
    conn.close()
    return bookings

def register_user(full_name, email, phone, password):
    conn = get_connection()
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    try:
        cursor.execute("""
            INSERT INTO users (full_name, email, phone, password)
            VALUES (?, ?, ?, ?)
        """, (full_name, email, phone, hashed_password))

        conn.commit()
        return True, "Registration successful!"

    except sqlite3.IntegrityError:
        return False, "Email already registered."

    finally:
        conn.close()

def login_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT user_id, full_name, email, password
        FROM users WHERE email = ?
    """, (email,))

    user = cursor.fetchone()
    conn.close()

    if user and bcrypt.checkpw(
        password.encode("utf-8"),
        user[3].encode("utf-8")
    ):
        return True, user[:3]

    return False, "Invalid email or password."


def update_user_profile(user_id, full_name, phone):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE users
            SET full_name = ?, phone = ?
            WHERE user_id = ?
        """, (full_name, phone, user_id))

        conn.commit()
        return cursor.rowcount > 0

    finally:
        conn.close()


create_tables()
print("Travel India database created successfully!")
