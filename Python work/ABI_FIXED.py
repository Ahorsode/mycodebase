from datetime import datetime

def wfile(habit_choice): 
    with open("Habit.txt", "a") as file:  
        current_date = datetime.now().strftime("%Y-%m-%d")
        current_time =datetime.now().strftime("%H:%M:%S")
        if habit_choice == "1":
            file.write(f" exercise -  {current_date} - {current_time} \n")
        elif habit_choice == "2":   
            file.write(f" reading (30+ mins) - {current_date} - {current_time}\n")
        elif habit_choice == "3":
            file.write(f" drank 8 glasses of water - {current_date} - {current_time}\n")

def rfile():
    try:
        with open("Habit.txt", "r") as file:
            lines = file.readlines()
            return [line.strip() for line in lines] if lines else ["No habits logged yet."]
    except FileNotFoundError:
        return ["No habits logged yet."]


habits = {
    "Exercise": 0,
    "Reading": 0,
    "Water": 0  
}

while True:
    print("\n🏆 HABIT STREAK TRACKER")
    print("1. Log Today's Habits")
    print("2. View Current Streaks")
    print("3. View All Logged Habits")
    print("4. Quit")
    
    choice = input("Choose (1-4): ")
    
    if choice == "1":
        print("\nWhich habit did you complete today?")
        print("1. Exercise")
        print("2. Reading (30+ mins)")
        print("3. Drank 8 glasses of water")
        habit_choice = input("Enter 1-3: ")
        
        if habit_choice in ["1", "2", "3"]:
            habit_name = list(habits.keys())[int(habit_choice)-1]
            habits[habit_name] += 1
            print(f"\n✅ {habit_name} streak: {habits[habit_name]} 🔥🔥🔥!")
            wfile(habit_choice)
        else:
            print("❌ Invalid choice")
    
    elif choice == "2":
        print("\nCURRENT STREAKS:")
        for habit, days in habits.items():
            print(f"{habit}: {days} Times Today!")
    
    elif choice == "3":
        logged_habits = rfile()
        print("\n📄 All logged habits:")
        for habit in logged_habits:
            print(f"- {habit}")
    
    elif choice == "4":
        print("\nKeep building those streaks! 💪")
        break
    
    else:
        print("Invalid input. Try again.")
