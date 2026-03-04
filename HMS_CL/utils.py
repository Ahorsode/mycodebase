import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_menu(options, title):
    print(f"\n{title}")
    print("=" * len(title))
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if 1 <= choice <= len(options):
                return choice
            print(f"Please choose between 1 and {len(options)}")
        except ValueError:
            print("Invalid input. Please enter a number.")