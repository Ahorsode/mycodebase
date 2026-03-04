total_score=0
score = float(input('enter the scores (enter -1 to stop the scores entering): '))

while score != -1:
    total_score += score 
    score = float(input('enter the scores (enter -1 to stop the scores entering): '))

print('total score: ',total_score)
    