from database import execute_query, fetch_all, fetch_one

# ========== Add New Item ==========
def add_item(name, quantity, price):
    """
    Add a new item to the inventory.
    """
    query = """
    INSERT INTO inventory (name, quantity, price)
    VALUES (%s, %s, %s)
    """
    execute_query(query, (name, quantity, price))
    return f"Item '{name}' added successfully."

# ========== Update Item Quantity ==========
def update_item_quantity(item_id, quantity):
    """
    Update the quantity of an existing inventory item.
    This could be for adding or removing stock.
    """
    query = "UPDATE inventory SET quantity = quantity + %s WHERE item_id = %s"
    execute_query(query, (quantity, item_id))
    return f"Item ID {item_id} quantity updated."

# ========== View Inventory ==========
def view_inventory():
    """
    Retrieve all items in the inventory.
    """
    query = "SELECT * FROM inventory"
    items = fetch_all(query)
    return items

# ========== Stock Alerts ==========
def check_stock_alerts(threshold=5):
    """
    Check which items have stock less than the threshold.
    """
    query = "SELECT * FROM inventory WHERE quantity < %s"
    low_stock_items = fetch_all(query, (threshold,))
    return low_stock_items
