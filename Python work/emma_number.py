age =int(input ("Enter merlo's age "))
if age>17:
    print('Welcome, wise wizard! ')
    tem=int(input('We are going to mix a potin \n what is the temperature on the your potion \n input:  '))
    if tem<101 and tem >0 :
        print('potion is stable. ')
        cho=int(input ('magical menu selection \n 1.cast a spell \n 2.brew a potion \n 3.teleport home \n choice: '))
        while cho not in {1,2,3}:
            print ('Invalid number, enter again ')
            cho=int(input ('magical menu selection \n 1.cast a spell \n 2.brew a potion \n 3.teleport home \n choice: '))
            
        match cho:
            case 1:
                print ('casting a spell.....')

            case 2:
                print ('brew a potion.....')
                    
            case 3:
                print ('teleport home.......')
    
        elm=(input ('the elemental test   \n enter your an elemental type (fire, water, earth, air) \n choice: '))
        elm= elm.lower
        while elm not in {'fire','water','earth','air'}:
            print ('Invalid element, enter again ')
            elm=(input ('the elemental test   \n enter your an elemental type (fire, water, earth, air) \n choice: '))
        
        if elm=='fire':
            print ('you chose the power of fire!')
            
        if elm=='earth':
            print ('you chose the power of earth!')
            
        if elm=='water':
            print ('you chose the power of water!')
            
        if elm=='air':
            print ('you chose the power of air!')
    
    
        MAx=5
        for attm in range (MAx):
            code=input('enter the secret code :')
            if code =='1234':
                print('access granted!') 
                print ('the magic school grade')
                score=int(input ('enter your score: '))
                if score>89 and score<101:
                    print('Grade A - excellent!')
                
                elif score>74 and score<90:
                    print('Grade B - good job!')
                
                elif score>59 and score>75:
                    print('Grade C - You can do better!')
                    
                else:
                    print ('Grade F- needs improvement.')

                
                
                
                while True:
                    dra=int(input('the magical ingredient validator\n enter a number of the dragon scales merlo \n input: '))
                    
                    if dra not in  [1,2,3,4,5,6,7,8,9,10]:
                        dra=int(input('invalid number \n enter a number of the dragon scales merlo \n input: '))
                        
                    else:
                        break
                    
                print('the spell name comparator ')
                
                
                
                while True:
                    naem1=input('spell the name 1 ')
                    naem2=input('spell the name 2 ')
                    if naem1 !='abracadabra' and naem2!='alakazam':
                        print ('wrong names enter again')
                        naem1=input('spell the name 1 ')
                        naem2=input('spell the name 2 ')    
                                            
                    else:
                        break
                    
                    
                prot=int(input('The Mysterious Portal \n \n enter your magic level (1 to 5)'))
                while prot>5:
                    prot=int(input('invalid number  \n \n Enter your magic level (1 to 5)'))
                           
                match prot:
                    case 1:
                        print ('You have arrived at the Enchanted Forest.')
                        
                    case 2:
                        print('You have arrived at the Mystic Mountain ')
                    case 3:
                        print('You have arrived at the Crystal Caves.')
                    case 4:
                        print('You have arrived at the Shadow Realm ')
                    case 5:
                        print("You have arrived at the Dragon's Lair ")
            
                print('The Elemental Power Check ')
                
                if elm=='fire':
                    print ('Merlo can control Fire!')
                    
                if elm=='earth':
                    print ('Merlo can control  Earth!')
                    
                if elm=='water':
                    print ('Merlo can control   Water!')
                    
                if elm=='air':
                    print ('Merlo can control  Air!')
                    
                break
        
                
                
            
                
                
        
            else :
                print ('Invalid code, enter again ')
                code=input('enter the secret code :')
                if attm == MAx-1:
                    print('Maximum attempts reached')
                
            

            

                    
        
            
        
         
    elif tem<0:
        print ('potion will freeze! ')
    
    else :
        print('potion will explode! ')
        
    
    
    
    
else :
    print('you are too young to be a wizard! ')