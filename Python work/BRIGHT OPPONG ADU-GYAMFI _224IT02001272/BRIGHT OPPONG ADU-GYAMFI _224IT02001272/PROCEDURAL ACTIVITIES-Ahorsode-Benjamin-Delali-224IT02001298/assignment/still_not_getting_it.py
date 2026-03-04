def scores():
    math = int(input("Enter the score for Math: "))
    english = int(input("Enter the score for English: "))
    scince = int(input("Enter the score for Scince: "))
    return math, english, scince

def main():
    num_students = int(input("Enter the number of students: "))
    for i in range(num_students):
        math, english, scince = scores()
        print(f"Student {i + 1} scores are: Math: {math}, English: {english}, Scince: {scince}")
    