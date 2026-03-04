#develop a python program for student records
#1. the program should ask the user to enter for the number of syudents
#2 for each student ask for their score in math, scince and english
#validate the scores make sure they are number and within 0-100
#use a function

def get_score_math():
    return float(input("Enter the score for math: "))

def get_score_science():
    return float(input("Enter the score for science: "))

def get_score_english():
    return float(input("Enter the score for english: "))

number_of_students = int(input("Enter the number of students: "))
for i in range(number_of_students):
    math = get_score_math()
    science = get_score_science()
    english = get_score_english()
    print(f"Enter the scores for the next student {i + 1}")
    
if number_of_students < 1:
    print("Invalid input")
    
elif get_score_english < 0:
    print("Invalid input")
        
elif get_score_math < 0:
    print("Invalid input")
    
else:
    print("The scores are(math, scince, english): ", math , science, english)
        

    
    
    