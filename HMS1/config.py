# config.py

# Database Configuration
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",  # Default for XAMPP
    "database": "hospital_management"  # Changed from hospital_db
}
# Email Configuration for reminders
EMAIL_CONFIG = {
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587,
    "email": "youremail@example.com",
    "password": "your_email_password"
}

# Stock Threshold (for alerts)
STOCK_THRESHOLD = 10

# Appointment Reminder Settings
REMINDER_HOURS_BEFORE = 24  # Send reminders 24 hours before the appointment

# Other App Settings (optional)
APP_TITLE = "Hospital Management System"
