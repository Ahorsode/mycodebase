# # # # keep=int(999) 
# # # # while keep != 999:
# # # #     print('new')
# # # #     print(keep)
# # # #     keep=+1
# # # # def pass_it(x,y):
# # # #     z = x,',',y
# # # # num1 = 4
# # # # num2 = 8
# # # # answer = pass_it(num1,num2)
# # # # print(answer)

# # # item =1
# # # subtotal=0
# # # while item<=5:
# # #     price= int(input(f'Enter the price of the item {item}: '))
    
# # #     subtotal=subtotal+price
# # #     item=item+1
   

# # # tax= subtotal*0.07
# # # total=subtotal+tax  
# # # print(f'The subtotal is: {subtotal}')
# # # print(f'The tax is: {tax}')
# # # print(f'The total is: {total}')


    
    

from datetime import datetime, timedelta

# # # Step 1: Define starting date (from a string)
# # date_string = "2023-10-10"
# # start_date = datetime.strptime(date_string, "%Y-%m-%d")

# # # Step 2: Add days
# # days_to_add = 9
# # future_date = start_date + timedelta(days=days_to_add)

# # # Step 3: Format and print
# # formatted_date = future_date.strftime("%A, %B %d, %Y")  # e.g., "Sunday, October 15, 2023"
# # print(f"Starting Date: {start_date.strftime('%Y-%m-%d')}")
# # print(f"Days to Add: {days_to_add}")
# # print(f"Future Date: {formatted_date}")

# formatted_date = future_date.strftime("%Y-%m-%d")
# print(f"Future Date: {formatted_date}")  # e.g., "2023-10-15"
start_date = datetime.strptime('2025-04-10', '%Y-%m-%d')  # Convert string to datetime
days_to_add = 5  # Can be positive (future) or negative (past)
future_date = start_date + timedelta(days=days_to_add)  # Perform date arithmetic
print(f"Future Date: {future_date.strftime('%Y-%m-%d')}")  # Print the result