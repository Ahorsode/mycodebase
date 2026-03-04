# class point():
#     def __init__(self, a, b):
#         self.x=a
#         self.y=b
        
# p = point(2, 8) 
      
# print(p.x)        
# print(p.y)        

class flight():
    def __init__(self, capacity):
        self.capacity=capacity
        self.passengers = []
        
    def add_passenger(self, name):
        if not self.open_seats():
            return False
        self.passengers.append(name) 
        return True
    def open_seats(self):
        return self.capacity-len(self.passengers)   

Flight= flight(3)    
people = ['harry', 'ron', 'hermione','ginny'] 

for person in people:
    success = Flight.add_passenger(person)
    if success: 
        print(f"added {person} to the flight successfully")
    else :
        print(f"No available seats for {person}")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    