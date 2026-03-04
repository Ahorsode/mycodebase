
def get_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'


subjects = ['Maths', 'Science', 'English', 'History', 'Arts']
results = {}
subtotal=0

for subject in subjects:
    while True:
        try:
            score = float(input(f"Enter score for {subject}: "))
            subtotal=subtotal+score
            if 0 <= score <= 100:
                results[subject] = (score, get_grade(score))
                break
            else:
                print("Please enter a score between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")
avg=subtotal//5
print("\n+-------------------------------+")
print("| Subject  | Score | Grade |")
print("|----------|-------|-------|")
for subject, (score, grade) in results.items():
    print(f"| {subject:<8} | {score:>5} |   {grade}   |")
print("+-------------------------------+") 
print (f'Average: {avg} |Grade: {get_grade(avg)}')

