name=input("Please enter your name: ")
age=int(input ('enter your age: '))
print('your age is:',age)
print("Hello,",name,age)
if age >=20 and age<80:
    print("You can vote !!")
    
elif age==80:
    print("You can't vote") 
    
while age<0:
    age=int(input(' Invalid age enter again: '))
    
else :
    print("You can't vote")
    
    
cou=1
while cou <=6:
    print('who are you')
    cou += 1

print(cou)


