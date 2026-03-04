# Daily Habit Streak Tracker
habits = {
    "Exercise": 0,
    "Reading": 0,
    "Water": 0  # Glasses of water drank
}

while True:
    print("\n🏆 HABIT STREAK TRACKER")
    print("1. Log Today's Habits")
    print("2. View Current Streaks")
    print("3. Quit")
    
    choice = input("Choose (1-3): ")
    
    if choice == "1":
        print("\nWhich habit did you complete today?")
        print("1. Exercise")
        print("2. Reading (30+ mins)")
        print("3. Drank 8 glasses of water")
        habit_choice = input("Enter 1-3: ")
        
        if habit_choice in ["1", "2", "3"]:
            habit_name = list(habits.keys())[int(habit_choice)-1]
            habits[habit_name] += 1
            print(f"\n✅ {habit_name} streak: {habits[habit_name]} days!")
        else:
            print("❌ Invalid choice")
    
    elif choice == "2":
        print("\nCURRENT STREAKS:")
        for habit, days in habits.items():
            print(f"{habit}: {days} {'day' if days == 1 else 'days'}")
    
    elif choice == "3":
        print("\nKeep building those streaks! 💪")
        break
    
    else:
        print("Invalid input. Try again.")
