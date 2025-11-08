# db_manager.py
import sqlite3
import os
from models import Drug
from config import DATABASE_URL

def init_db():
    """
    Initializes the database, creating the 'drugs' table if it doesn't exist.
    """
    # Ensure the directory for the database file exists
    os.makedirs(os.path.dirname(DATABASE_URL), exist_ok=True)

    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    # Remove pharmacy and location columns from CREATE TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS drugs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            -- Remove pharmacy TEXT NOT NULL,
            -- Remove location TEXT NOT NULL,
            date_added TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def add_drug(drug: Drug):
    """
    Updates the price of an existing drug if the name matches, otherwise adds a new drug entry.
    """
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    
    # First, check if a drug with the same name already exists
    cursor.execute("SELECT id FROM drugs WHERE name = ?", (drug.name,))
    existing_record = cursor.fetchone()
    
    if existing_record:
        # If it exists, update the price and date_added
        # Note: This updates the date_added to the current time when updated
        cursor.execute("""
            UPDATE drugs
            SET price = ?, date_added = ?
            WHERE name = ?
        """, (drug.price, drug.date_added, drug.name))
        print(f"Updated price for {drug.name}") # Optional: Print confirmation
    else:
        # If it doesn't exist, insert a new record
        cursor.execute("""
            INSERT INTO drugs (name, price, date_added)
            VALUES (?, ?, ?)
        """, (drug.name, drug.price, drug.date_added))
        print(f"Added new drug {drug.name}") # Optional: Print confirmation
        
    conn.commit()
    conn.close()

def get_all_drugs():
    """
    Fetches all drug entries from the database.
    """
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row # This allows accessing columns by name
    cursor = conn.cursor()
    # Remove pharmacy and location from SELECT
    cursor.execute("SELECT name, price, date_added FROM drugs ORDER BY date_added DESC") # Remove , pharmacy, location
    rows = cursor.fetchall()
    conn.close()
    # Return list of dicts matching the SELECT statement
    return [dict(row) for row in rows]