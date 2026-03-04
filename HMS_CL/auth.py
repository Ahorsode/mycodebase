import mysql.connector
import bcrypt
import config
import utils

def get_db_connection():
    return mysql.connector.connect(**config.DB_CONFIG)

def login():
    utils.clear_screen()
    print("Login to Hospital Management System")
    username = input("Username: ")
    password = input("Password: ")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()

    if user and bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
        print(f"Welcome, {user['full_name']}!")
        input("Press Enter to continue...")
        return user
    else:
        print("Invalid credentials. Try again.")
        input("Press Enter to continue...")
        return None

def view_users():
    utils.clear_screen()
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT user_id, username, role, full_name, email FROM users")
    users = cursor.fetchall()
    cursor.close()
    conn.close()

    print("Registered Users:")
    for user in users:
        print(f"ID: {user['user_id']}, Username: {user['username']}, Role: {user['role']}, "
              f"Name: {user['full_name']}, Email: {user['email']}")
    input("Press Enter to continue...")