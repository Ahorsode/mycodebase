num=int(input('enter the number of student: '))
num=num+1
math2='Math'
math4='English'
math5='science'
def noe():
    snum=1

    while snum<num:
        math=int(input(f'enter student {snum} {math2} score: '))
        worng(math ,snum,math2)   
        math1=int(input(f'enter student {snum} {math4} score: '))
        worng(math1 ,snum,math4)
        math3=int(input(f'enter student {snum} {math5} score: '))
        worng(math3 ,snum,math5)
        snum +=1
        
def worng(new ,ok, noo):
    if new <100 and new<0:
        while True:
            print('wrong')
            new=input(f'enter student {ok} {noo} math score: ')
            
'''
   while new>100:
        print('wrong')
        new=input(f'enter student {ok} {noo} math score: ')
        break   
    while new<0:
        print('wrong')
        new=i3nput(f'enter student {ok} {noo} math score: ')
        break  '''   

noe()
            
    
    
    
    

