amount = float(input('Enter your principal to be deposited into your account: '))
interest_rate = float(input('Enter the annual interest rate (in decimal form, e.g. 5% = 0.05): '))
t = float(4)  # assuming the interest is compounded annually
n = float(1)  # number of years

total = amount * ((1 + (interest_rate/t)) ** (t*n))

print(f'Your total amount after 4 years is: {total:.2f} ')

