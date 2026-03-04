num1 = int(input("Enter the dividend: "))
num2 = int(input("Enter the divisor: "))

if num2 == 0:
    print("Error: Cannot divide by zero!")
elif num1 % num2 == 0:
    print(f"{num1} can be evenly divided by {num2}.")
else:
    print(f"{num1} cannot be evenly divided by {num2}.")
2