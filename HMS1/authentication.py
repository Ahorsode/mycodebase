from database import fetch_one

def login_user(username, password):
    """
    Verifies username and password.
    Returns role if login is successful, else returns None.
    """
    query = "SELECT role FROM users WHERE username = %s AND password = %s"
    result = fetch_one(query, (username, password))
    if result:
        return result[0]  # Return role
    return None

def get_user_id(username):
    """
    Get the user_id from the username.
    Useful after login for tracking who is logged in.
    """
    query = "SELECT user_id FROM users WHERE username = %s"
    result = fetch_one(query, (username,))
    if result:
        return result[0]
    return None
