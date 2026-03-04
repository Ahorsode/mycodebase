
def write_conversation():
    
    print(f"type '#stop' to end  conversation ")
    while True:
        text = input("Enter the conversation: ")
        if text == "#stop":
            break
            
    print("Conversation written successfully")
   

write_conversation()