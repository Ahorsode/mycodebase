amount=float(input('Enter your principal to be deposited into your account '))
interest_rate=float (input('enter the annual interest rate  '))
t=float(4)
total=float (amount*((1+(interest_rate/t))**(t*4)))
print(f'your total amount after 4 years is {total:.2f}')













