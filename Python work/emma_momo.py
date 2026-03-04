#MTN MOMO TRANSFER
print('************************************************')
print('*\tWelcome to Mobile Money PlatForm       *\n************************************************')
Momo_Code = input("Enter Your MOMO code\nUSSD: ")
if Momo_Code == '*170#':
    print('\tMTN MOMO\n************************\n')
    choice = int(input('1. Transfer Money\n2. MomoPay\n3. Airtime/Bundle\n4. Exit\nChoice: '))
    match choice:
        case 1:
            print('\n\tTRANSFER MONEY\n******************************')
            choice1 = int(input('\n1. Momo User\n2.Other Networks\nChoice: '))
            if choice1 == 1:
                number = input('\nEnter Mobile Number\nInput: ')
                if number[:3] in ['024', '025', '054', '055', '053'] and len(number) == 10:
                    confirm = input('\nConfirm Mobile Number\nInput: ')
                    if confirm == number:
                        amount = float(input('\nEnter amount to be sent\nAmount: '))
                        reference = input('\nEnter Reference\n-> ')
                        fee = 0.01 * amount
                        if amount > 100:
                            tax = 0.075 * amount
                            totalCharges = fee + tax
                            totalAmount = amount +totalCharges
                            print('\nTransfer GHS %4.2f to %s\nReference: %s\nFee charge is %4.2f\nTax charge is %4.2f\nTotal amount is %4.2f.' %(amount, number, reference, fee, tax, totalAmount))
                            while True:
                                pin = input("\nEnter Momo pin (4 digits) or any key to cancel\n-> ")  # Keep input as a string
                                if not pin.isdigit():  # Check if input is non-numeric (cancel case)
                                    print("\nTransaction Cancelled.")
                                    break

                                if len(pin) == 4:  # Ensure pin is exactly 4 digits long
                                    confirm = int(input("\nEnter 1 to confirm\n-> "))
                                    if confirm == 1:
                                        print("\nTransaction Successful.")
                                    else:
                                        print("\nTransaction Cancelled.")
                                    break  # Exit loop after successful transaction

                                else:
                                    print("\nInvalid PIN. Please enter a 4-digit PIN.")
                        else:
                            totalCharges = fee
                            totalAmount = amount +totalCharges
                            print('\nTransfer GHS %4.2f to %s\nReference: %s\nFee charge is %4.2f\nTax charge is 0.00\nTotal amount is %4.2f.' %(amount, number, reference, fee, totalAmount))
                            while True:
                                pin = input("\nEnter Momo pin (4 digits) or any key to cancel\n-> ")  # Keep input as a string
 
                                if not pin.isdigit():  # Check if input is non-numeric (cancel case)
                                    print("\nTransaction Cancelled.")
                                    break

                                if len(pin) == 4:  # Ensure pin is exactly 4 digits long
                                    confirm = input("\nEnter 1 to confirm\n-> ")
                                    if confirm == '1':
                                        print("\nTransaction Successful.")
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                        
                                    else:
                                        print("\nTransaction Cancelled.")
                                    break  
                                
                                

                                else:
                                    print("\nInvalid PIN. Please enter a 4-digit PIN.")
                    else:
                        print("Mobile number confirmation failed.")
                else:
                    print('Invalid Mobile Number. Ensure it is 10 digits and starts with 024, 025, 054, 055, or 053.')
        case 2:
            ent=int(input('MoMoPay&Pay Bill \n 1.MoMoPay \n 2.Pay Bill \n 3.GhQR \n 4.Fuels\n 5.Ghana.GOV \n 0.Back\nChoice'))
            match ent:
                case 1:
                    mat=input('Enter Merchant id/Payment Reference')
                
                case 2:
                    PABILL=int(input('Pay Bill \n 1.Utilities \n 2.TV& Entertainment 3.School Fees  \n 4.MTN Bills\n 5.General Payment \n 5.EVD \n 0.Back\nChoice'))
                    match PABILL:
                        case 1:
                            ufent=int(input('Utilities \n1.ECG \n2.Ghana Water  \n0.Back\nChoice')) 
                            match ufent:
                                case 1:
                                    eufent=int(input('ECG \n1.Pay ECG Bill \n0.Back\nChoice'))
                                    match eufent:
                                        case 1:
                                            meternum=input('Enter the meter number: ')
                                            if len(meternum) == 10:
                                                confirm1 = input('\nConfirm Meter Number\nInput: ')
                                                if confirm1 == meternum:
                                                    amount = float(input('\nEnter amount to be sent\nAmount: '))
                                                    print(f'\nPayment of GHS{amount}  \nto: {meternum} Meter number' )
                                                    while True:
                                                        pin = input("\nEnter Momo pin (4 digits) or any key to cancel\n-> ") 
                                                        if not pin.isdigit():  
                                                            print("\nTransaction Cancelled.")
                                                            break

                                                        if len(pin) == 4:
                                                            confirm = int(input("\nEnter 1 to confirm\n-> "))
                                                            if confirm == 1:
                                                                print("\nTransaction Successful.")
                                                            else:
                                                                print("\nTransaction Cancelled.")
                                                                break 
                                                            break

                                                        else:
                                                            print("\nInvalid PIN. Please enter a 4-digit PIN.")
                                         
                                                            break
                                        
                                        case 0:
                                             print("Exiting...")              
                                case 2:
                                    eufent=int(input('Ghana Water \n1.Pay Water Bills \n0.Back\nChoice'))   
                                    match eufent:
                                        case 1:
                                            meternum=input('Enter the meter number: ')
                                            if len(meternum) == 10:
                                                confirm1 = input('\nConfirm Meter Number\nInput: ')
                                                if confirm1 == meternum:
                                                    amount = float(input('\nEnter amount to be sent\nAmount: '))
                                                    print(f'\nPayment of GHS{amount}  \nto: {meternum} Meter number' )
                                                    while True:
                                                        pin = input("\nEnter Momo pin (4 digits) or any key to cancel\n-> ") 
                                                        if not pin.isdigit():  
                                                            print("\nTransaction Cancelled.")
                                                            break

                                                        if len(pin) == 4:
                                                            confirm = int(input("\nEnter 1 to confirm\n-> "))
                                                            if confirm == 1:
                                                                print("\nTransaction Successful.")
                                                            else:
                                                                print("\nTransaction Cancelled.")
                                                                break 
                                                            break

                                                        else:
                                                            print("\nInvalid PIN. Please enter a 4-digit PIN.")
                                                        
                                                        break  
                                        case 0:
                                             print("Exiting...")                        
                                case 0:
                                    print("Exiting...")          
                        case 2:
                            ufent=int(input('TV&Entertainment \n1.DStv  \n2.Startimes \n3.GCNET Payment   \n0.Back\nChoice'))
                            match ufent:
                                case 1:
                                    noo=input('WELCOME TO M ULTICHOCE GHANA \n Enter Smart card Number/IUC Number: ')
                                    if len(noo) == 10:
                                                confirm1 = input('\nConfirm Meter Number\nInput: ')
                                                if confirm1 == noo:
                                                    amount = float(input('\nEnter amount to be sent\nAmount: '))
                                                    print(f'\nPayment of GHS{amount}  \nto: {noo} Meter number' )
                                                    while True:
                                                        pin = input("\nEnter Momo pin (4 digits) or any key to cancel\n-> ") 
                                                        if not pin.isdigit():  
                                                            print("\nTransaction Cancelled.")
                                                            break

                                                        if len(pin) == 4:
                                                            confirm = int(input("\nEnter 1 to confirm\n-> "))
                                                            if confirm == 1:
                                                                print("\nTransaction Successful.")
                                                            else:
                                                                print("\nTransaction Cancelled.")
                                                                break 
                                                            break

                                                        else:
                                                            print("\nInvalid PIN. Please enter a 4-digit PIN.")
                                                        
                                                        break  
                                case 2:
                                    noo=input('WELCOME TO M ULTICHOCE GHANA \n Enter Smart card Number/IUC Number: ')
                                    if len(noo) == 10:
                                                confirm1 = input('\nConfirm Meter Number\nInput: ')
                                                if confirm1 == noo:
                                                    amount = float(input('\nEnter amount to be sent\nAmount: '))
                                                    print(f'\nPayment of GHS{amount}  \nto: {noo} Meter number' )
                                                    while True:
                                                        pin = input("\nEnter Momo pin (4 digits) or any key to cancel\n-> ") 
                                                        if not pin.isdigit():  
                                                            print("\nTransaction Cancelled.")
                                                            break

                                                        if len(pin) == 4:
                                                            confirm = int(input("\nEnter 1 to confirm\n-> "))
                                                            if confirm == 1:
                                                                print("\nTransaction Successful.")
                                                            else:
                                                                print("\nTransaction Cancelled.")
                                                                break 
                                                            break

                                                        else:
                                                            print("\nInvalid PIN. Please enter a 4-digit PIN.")
                                                        
                                                        break  
                                
                            

                                                
                                            
                                    
                                   
                case 3:
                    Tmat=input('Enter Merchant Terminal Id')
                
                case 4:
                    fent=int(input('Fuels \n1.BluPay \n2.BluPay  \n0.Back\nChoice')) 
                    
                case 5:
                    gTmat=input('Enter Merchant Terminal Id')
            
            
            
            
            
            
            
            
            
            
           # print("MomoPay functionality coming soon.")
        case 3:
            print("Airtime and Bundle purchases coming soon.")
        case 4:
            print("Exiting...")
        case _:
            print("Invalid choice. Please enter a valid option.")
            
else:
    print('UNKNOWN USSD.')    
