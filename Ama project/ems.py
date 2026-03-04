
def main():
    print("Welcome to Florence's Event Management System")
    print("1.User 🪄")
    print("2.Admin")
    print("3.Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        import user
        user.main()
    elif choice == 2:
        password = input("Enter password: ")
        if password == "admin":
            import admin
            
        else:
            print("Incorrect password")
            main()
        
    elif choice == 3:
        print("Exit")
    else:
        print("Invalid choice")
        print("Please try again")
        main()


main()