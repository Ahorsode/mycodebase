num=[1,2,3,4]
num2=[2,5,7,4]
num3=[8,2,1,6]
supernum=[]

if len(num)==len(num2) and len(num2)==len(num3):
    for i in range(len(num)):
        supernum.append(num[i])
        if num[i]  not in num2 and num2[i] not in supernum:
            supernum.append(num2[i])

        elif num[i] not in num3 and num[i] != num3[i]:
            supernum.append(num3[i])
        
        
    print(supernum)
else:
    print("The lists are not of the same length.")