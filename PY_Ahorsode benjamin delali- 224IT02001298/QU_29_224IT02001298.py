import re


password=input("Enter your pasword: ")

if len(password) < 8:
    print("Password must be at least 8 characters long.")
      
elif not re.search("[A-Z]", password):
    print("Password must contain at least one uppercase letter.")
    
elif not re.search("[0-9]", password):
    print ("Password must contain at least on number")
    
elif not re.search("[!@#$%^&*]", password):
    print("Password must contain at least one special character")
    
else:
    print("Password is valid.")