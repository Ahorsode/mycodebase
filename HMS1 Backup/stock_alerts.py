import mysql.connector
from database import connect_to_db  # Assuming a database connection helper
from config import STOCK_THRESHOLD

def check_stock_alerts():
    # Connect to the database
    db_conn = connect_to_db()
    cursor = db_conn.cursor()

    # Query to get medication names and current stock
    cursor.execute("SELECT medication_name, stock_quantity FROM inventory")
    medications = cursor.fetchall()

    # Define a stock threshold
    stock_threshold = 10  # Example: if stock is below 10 units, generate an alert

    # Loop through medications and check if any stock is below the threshold
    alerts = []
    for medication in medications:
        medication_name, stock_quantity = medication
        if stock_quantity < stock_threshold:
            alerts.append(f"Alert: Low stock on {medication_name}, only {stock_quantity} units left.")

    # Close database connection
    cursor.close()
    db_conn.close()

    # Return the generated alerts
    return alerts

def display_alerts():
    alerts = check_stock_alerts()
    if alerts:
        print("Stock Alerts:")
        for alert in alerts:
            print(alert)
    else:
        print("No stock alerts.")

if __name__ == "__main__":
    display_alerts()
