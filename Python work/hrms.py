import mysql.connector
#from datetime import datetime, timedelta

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="human_resource_manangement_system")

cursor = db.cursor()

import data


print('Welcome HRMS login page')

data.name=input ('Enter Employee ID: ')
password=input ('Enter Password: ')
cursor.execute("SELECT * FROM user_account WHERE Employee_ID=%s AND Password=%s", (data.name,password))
user = cursor.fetchone()


if user:
    if data.name=='admin':
        import admin
    
    else:
        import employee

else:
    print ('go away')
#if data.name=='Nsn100001':
 #   import employee
    