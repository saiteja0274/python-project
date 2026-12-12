import sqlite3


# Database Connection
def connect():
    return sqlite3.connect("courier.db")


# Create Database Table
def create_table():
    con = connect()

    con.execute("""
        CREATE TABLE IF NOT EXISTS bookings(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            phone TEXT,
            date TEXT,
            slot TEXT,
            weight REAL,
            distance REAL,
            charge REAL,
            tracking TEXT UNIQUE,
            status TEXT,
            UNIQUE(date, slot)
        )
    """)

    con.commit()
    con.close()


# Pickup Slots
slots = [
    "9AM-10AM",
    "10AM-11AM",
    "11AM-12PM",
    "2PM-3PM",
    "3PM-4PM"
]


# Show Available Slots
def available_slots(date):

    con = connect()

    cursor = con.execute(
        "SELECT slot FROM bookings WHERE date=?",
        (date,)
    )

    booked = [row[0] for row in cursor.fetchall()]

    con.close()

    free = [s for s in slots if s not in booked]

    return free


# Book Pickup Slot
def book_slot(name, phone, date, slot, weight, distance):

    if weight <= 0 or distance <= 0:
        raise ValueError("Invalid weight or distance")

    charge = 50 + (weight * 20) + (distance * 5)

    con = connect()

    try:
        cursor = con.execute("""
            INSERT INTO bookings
            (name, phone, date, slot, weight,
             distance, charge, tracking, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            name, phone, date, slot,
            weight, distance, charge,
            "TEMP", "Booked"
        ))

        booking_id = cursor.lastrowid

        tracking = "CR" + str(booking_id).zfill(6)

        con.execute(
            "UPDATE bookings SET tracking=? WHERE id=?",
            (tracking, booking_id)
        )

        con.commit()

        return tracking, charge

    except sqlite3.IntegrityError:
        raise Exception("Slot Already Booked!")

    finally:
        con.close()


# View My Bookings
def my_bookings(phone):

    con = connect()

    cursor = con.execute("""
        SELECT date, slot, charge, tracking, status
        FROM bookings WHERE phone=?
    """, (phone,))

    records = cursor.fetchall()

    con.close()

    return records


# Track Parcel
def track_parcel(tracking):

    con = connect()

    cursor = con.execute("""
        SELECT name, date, slot, status
        FROM bookings WHERE tracking=?
    """, (tracking,))

    record = cursor.fetchone()

    con.close()

    return record


# Update Parcel Status
def update_status(tracking, status):

    con = connect()

    cursor = con.execute("""
        UPDATE bookings
        SET status=?
        WHERE tracking=?
    """, (status, tracking))

    con.commit()

    result = cursor.rowcount

    con.close()

    return result