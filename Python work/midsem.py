count=1
stotal=0
while count<=5:
    price=int(input(f'enter the price of items {count} : '))
    stotal=stotal+price
    count+=1
    
tax=stotal*0.07
total=stotal+tax
print(f'subtotal: {stotal}')
print(f'tax: {tax}')
print(f'total: {total}')