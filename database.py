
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
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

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

create_tables()
print("Travel India database created successfully!")
