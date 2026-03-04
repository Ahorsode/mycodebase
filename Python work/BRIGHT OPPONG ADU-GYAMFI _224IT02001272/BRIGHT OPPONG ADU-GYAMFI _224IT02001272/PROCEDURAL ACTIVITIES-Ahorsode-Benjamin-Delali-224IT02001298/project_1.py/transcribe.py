#Create a new conversation file
#Write a conversation
#Read a conversation
#Update a conversation

def create_file():
    filename = input("Enter the name of the file: ") + ".txt"
    with open(filename, "w") as file:
        print(f"File {filename} created successfully")
        file.close()

def write_conversation():
    filename = input("Enter a file name: ") + ".txt"
    with open(filename, "a") as file:
        print("Type '#stop' to end the conversation")
        while True:
            text = input("Enter conversation: ")
            if text == "#stop":
                break
            file.write(text + "\n")
        print("Conversation added successfully")


def read_conversation():
    filename = input("Enter a file name: ") + ".txt"
    try:
        with open(filename, "r") as file:
            print("\n--------Conversation--------")
            print(file.read())
            print("----------------------------")
            file.close()
    except FileNotFoundError:
        print(f"File '{filename}' not found")
        

def update_conversation():
    filename = input("Enter a file name: ") + ".txt"
    try:
        with open(filename, "a") as file:
            print("Type '#stop' to end the conversation")
            while True:
                text = input("Enter conversation: ")
                if text == "#stop":
                    break
                file.write(text + "\n")
            print("Conversation added successfully")
    except FileNotFoundError:
        print(f"File '{filename}' not found")        
        
        
def main():
    print("Welcome to this Conversation Transcriber")
    print("Choose an option")
    print("1. Create a new conversation file")
    print("2. Write a conversation")
    print("3. Read a conversation")
    print("4. Update a conversation")
    print("5.Exit")
    
    choice = int(input("Enter your choice: "))
    if choice == 1:
        create_file()
    elif choice == 2:
        write_conversation()
    elif choice == 3:
        read_conversation()
    elif choice == 4:
        update_conversation()
    elif choice == 5:
        print("Goodbye")
    else:
        print("Invalid choice")

main()

