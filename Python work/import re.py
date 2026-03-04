import re

def check_password(password):
    if len(password) < 8:
        return "Invalid password: Must be at least 8 characters long."
    if not any(char.isupper() for char in password):
        return "Invalid password: Must contain at least one uppercase letter."
    if not any(char.islower() for char in password):
        return "Invalid password: Must contain at least one lowercase letter."
    if not any(char.isdigit() for char in password):
        return "Invalid password: Must contain at least one number."
    if not re.search(r'[@&_]', password):
        return "Invalid password: Must contain at least one special character (@, &, _)."

    return "Password is valid!"

password = input("Enter your password: ")
print(check_password(password))