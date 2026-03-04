import pyodbc

connection_string = (

    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=AHORSODE\\SQLEXPRESS;"
    "DATABASE=student_management;"
    "Trusted_Connection=Yes;"
    "TrustServerCertificate=Yes"

)

try:
    conn = pyodbc.connect(connection_string)
    print("Connection successful!")
    conn.close()
except Exception as e:
    print(f"Connection failed: {e}")