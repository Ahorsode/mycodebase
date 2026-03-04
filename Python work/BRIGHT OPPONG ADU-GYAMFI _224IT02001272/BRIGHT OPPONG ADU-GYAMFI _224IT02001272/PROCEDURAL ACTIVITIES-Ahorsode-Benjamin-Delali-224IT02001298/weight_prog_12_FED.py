
mass = float(input('Enter the mass of the object: '))

weight = mass * 9.8

print(f'Weight is {weight:.3f}N')

if weight > 499 :
    print('Its too heavy')
    
elif weight < 101 :
    print (' Its too light')
else :
    print ('Your good')