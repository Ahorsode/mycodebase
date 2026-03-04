
# Q1. write a program that checks to see if one integer evenly divied another

num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))

while num2 == 0:
    print("The second integer cannot be zero. Please enter a non-zero integer.")
    num2 = int(input("Enter the second integer: "))

if num1 % num2 == 0:
    print(f"{num1} is evenly divisible by {num2}.")
else:
    print(f"{num1} is not evenly divisible by {num2}.")





