def get_length():
    return float(input("Enter the length: "))

def get_width():
    return float(input("Enter the width: "))

def caculate_area(length, width):
    return length * width

def banku():
    length = get_length()
    width = get_width()
    area = caculate_area(length, width)
    print("The area of the rectangle is", area)
    
banku()