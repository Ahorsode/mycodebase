import auth1
import patient
import appointment
import pharmacy
import billing
import utils

def main():
    print("Welcome to Hospital Management System")
    user = auth1.login()
    if not user:
        print("Exiting system.")
        return

    role = user['role']
    while True:
        utils.clear_screen()
        print(f"Logged in as {user['full_name']} ({role})")
        if role == 'Admin':
            menu = [
                "Manage Patients", "Manage Appointments", "Manage Pharmacy Inventory",
                "Manage Billing", "View Users", "Logout"
            ]
        elif role == 'Doctor':
            menu = ["View Patients", "Manage Appointments", "View Medical Records", "Logout"]
        else:  # Receptionist
            menu = ["Manage Patients", "Manage Appointments", "Manage Billing", "Logout"]

        choice = utils.display_menu(menu, "Main Menu")
        if choice == len(menu):  # Logout
            print("Logging out...")
            break

        if role == 'Admin':
            if choice == 1:
                patient.admin_patient_menu()
            elif choice == 2:
                appointment.admin_appointment_menu()
            elif choice == 3:
                pharmacy.admin_pharmacy_menu()
            elif choice == 4:
                billing.admin_billing_menu()
            elif choice == 5:
                auth1.view_users()
        elif role == 'Doctor':
            if choice == 1:
                patient.view_patients()
            elif choice == 2:
                appointment.doctor_appointment_menu(user['user_id'])
            elif choice == 3:
                patient.view_medical_records()
        else:  # Receptionist
            if choice == 1:
                patient.receptionist_patient_menu()
            elif choice == 2:
                appointment.receptionist_appointment_menu()
            elif choice == 3:
                billing.receptionist_billing_menu()

if __name__ == "__main__":
    main()