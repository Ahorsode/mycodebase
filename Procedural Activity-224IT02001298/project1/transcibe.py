def create_file():
    filename = input("Enter the name of the file: ")+".txt"
    with open(filename, 'w')as file:
        print(f"file {filename} created successfully")
    main()


#create_file()

def write_conversation():
    filename= input("Enter the name of the file: ")+".txt"
    with open(filename, 'w')as file:
        print(f"type '#stop' to end  conversation ")
        while True:
            text = input("Enter the conversation: ")
            if text == "#stop":
                break
            file.write(text + "\n")
        print("Conversation written successfully")
    main()


#write_conversation()

def read_conversation():
    filename =input ("Enter the filename: ") + ".txt"
    try:
        with open(filename,"r") as file:
            print("\n=========conversation ========")
            print(file.read())
            print("\n=========conversation ========")
    except FileNotFoundError:
        print(f"file {filename} not found.")
    main()

        
def main():
    #while True:
    print("=========welcome my young padawan============")
    print ("1. Create a new conversation file \n 2. Write a conversation \n 3.Read a conversation \n 4. exit")
    choice=input('enter your choice')
    if choice =='1':
        create_file()
    
    elif choice=='3':
        read_conversation()
    elif choice=='2':
        write_conversation()
        
    elif choice=='4':
        print ('go away ')
        
    else:
        print('Inalid choice please try again')
        main()

        
main()
    

            