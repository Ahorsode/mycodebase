import mysql.connector
from config import DB_CONFIG

# Global connection variable
db = None
cursor = None

def connect():
    global db, cursor
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="hospital_management"
        )
        cursor = db.cursor(buffered=True)
        print("Database connection successful.")  # Removed Unicode symbol
    except mysql.connector.Error as err:
        print("Database connection failed:", err)

# Rest of the file remains the same...
def get_cursor():
    if db is None or cursor is None:
        connect()
    return cursor

def commit():
    if db:
        db.commit()

def close():
    if db:
        db.close()

# Optional: run query helpers
def fetch_all(query, params=None):
    cur = get_cursor()
    cur.execute(query, params or ())
    return cur.fetchall()

def fetch_one(query, params=None):
    cur = get_cursor()
    cur.execute(query, params or ())
    return cur.fetchone()

def execute_query(query, params=None):
    cur = get_cursor()
    cur.execute(query, params or ())
    commit()


