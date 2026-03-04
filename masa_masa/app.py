from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import pyodbc
from pydantic import BaseModel
import os

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# MSSQL connection configuration
connection_string = (
    
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=AHORSODE\\SQLEXPRESS;"
    "DATABASE=student_management;"
    "Trusted_Connection=Yes;"
    "TrustServerCertificate=Yes"
)

def get_db_connection():
    return pyodbc.connect(connection_string)

# Pydantic model for student data validation
class Student(BaseModel):
    student_name: str
    email: str
    phone: str | None = None
    course: str | None = None

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/students")
async def get_students():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, student_name, email, phone, course, submission_date 
            FROM students
            ORDER BY submission_date DESC
        """)
        students = []
        for row in cursor:
            students.append({
                "id": row.id,
                "student_name": row.student_name,
                "email": row.email,
                "phone": row.phone,
                "course": row.course,
                "submission_date": row.submission_date.isoformat()
            })
        conn.close()
        return students
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/students")
async def add_student(student: Student):
    try:
        if not student.student_name or not student.email:
            raise HTTPException(status_code=400, detail="Name and email are required")

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO students (student_name, email, phone, course)
            VALUES (?, ?, ?, ?)
        """, (student.student_name, student.email, student.phone, student.course))
        conn.commit()
        conn.close()
        return {"message": "Student added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)