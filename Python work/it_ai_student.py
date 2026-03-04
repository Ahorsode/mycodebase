ussd='*'
ppin='1234'
code=input('enter the ussd  ')
while code != ussd:
    code=input('enter the ussd again  ')

print ('enter your option \n 1.airtime self \n 2.airtime for others')
opt=input('enter your option: ')

while opt not in ['1','2']:
    print ('enter your option \n 1.airtime self \n 2.airtime for others')
    opt=input('enter your option: ')
    
if opt =="1":
    amut=input('enter the amount of you want to buy')
    pin=input('enter your pin or # to eixt ')
   
   
else :
    num=('enter the user number ')
    num1= ('enter the number again')
    while num != num1:
        num=('enter the user number ')
        num1= ('enter the number again')
        