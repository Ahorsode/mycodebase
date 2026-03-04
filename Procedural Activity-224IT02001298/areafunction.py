def get_length():
    return float (input ("please enter the lenght: "))

def get_width():
    return float (input("please enter the width: "))

def calcutate_area(length, width):
    return length * width

def main():
    length=get_length()
    width=get_width()
    area=calcutate_area(length, width)
    print (f"welcome please this is the area: {area}")
    
main()
    
    
