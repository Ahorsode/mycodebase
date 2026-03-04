import schedule
import time
from datetime import datetime, timedelta
from database import execute_query, fetch_all
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import EMAIL_CONFIG, REMINDER_HOURS_BEFORE

# ========== Add Reminder ==========
def add_reminder(appointment_id, reminder_time):
    """
    Add a reminder for a specific appointment.
    Reminder time is a datetime object representing when to remind.
    """
    query = """
    INSERT INTO reminders (appointment_id, reminder_time)
    VALUES (%s, %s)
    """
    execute_query(query, (appointment_id, reminder_time))
    return "Reminder set successfully."

# ========== View Reminders ==========
def view_reminders():
    """
    View all reminders that have been set.
    """
    query = "SELECT * FROM reminders"
    reminders = fetch_all(query)
    return reminders

# ========== Send Reminder ==========
def send_email_reminder(patient_email, appointment_time):
    """
    Send an email reminder to the patient.
    """
    sender_email = "your_email@gmail.com"
    sender_password = "your_email_password"
    subject = "Appointment Reminder"
    body = f"Dear Patient, \n\nThis is a reminder for your appointment scheduled on {appointment_time}.\n\nBest regards,\nYour Hospital"

    # Setting up the MIME
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = patient_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    # Send email
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, patient_email, text)
        server.quit()
        print("Reminder sent successfully!")
    except Exception as e:
        print(f"Error sending reminder: {e}")

# ========== Schedule Reminders ==========
def schedule_reminders():
    """
    Schedule all reminders based on the reminder times.
    This runs in the background and sends reminders at the correct time.
    """
    reminders = view_reminders()
    
    for reminder in reminders:
        appointment_time = reminder[2]  # Assuming the appointment_time is in the 3rd column
        reminder_time = reminder[3]  # The reminder time is stored in the 4th column
        
        # Calculate how long until the reminder time
        delay = (reminder_time - datetime.now()).total_seconds()
        
        if delay > 0:
            # Schedule the reminder to send
            schedule.every().day.at(reminder_time.strftime("%H:%M")).do(send_email_reminder, "patient_email@example.com", appointment_time)
    
    while True:
        schedule.run_pending()
        time.sleep(1)
