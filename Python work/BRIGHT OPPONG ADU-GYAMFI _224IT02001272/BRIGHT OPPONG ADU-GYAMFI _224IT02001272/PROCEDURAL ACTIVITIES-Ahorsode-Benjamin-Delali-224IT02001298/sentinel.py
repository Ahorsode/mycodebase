# A sentinel value is a value that pauses a loop
totalscore = 0
score = float (input("Enter your score (enter negative 1 to stop the input requirement): "))

while score != -1:
    totalscore += score
    score = float (input("Enter your score (enter negative 1 to stop the input requested): ")) 
print("Total score: ", totalscore)