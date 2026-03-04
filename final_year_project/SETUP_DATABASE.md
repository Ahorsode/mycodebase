# Database Setup Guide

## Prerequisites
- MySQL Server installed and running
- Python 3.8+ installed
- Virtual environment activated

## Step 1: Create Database

Open MySQL command line or MySQL Workbench and run:

```sql
CREATE DATABASE IF NOT EXISTS prestige_events;
USE prestige_events;
```

## Step 2: Run Schema

Execute the schema file to create all tables:

```bash
mysql -u root -p prestige_events < database/schema.sql
```

Or in MySQL Workbench:
1. Open `database/schema.sql`
2. Execute the entire script

## Step 3: Seed Database

Populate the database with sample data:

```bash
mysql -u root -p prestige_events < database/seeds.sql
```

Or in MySQL Workbench:
1. Open `database/seeds.sql`
2. Execute the entire script

## Step 4: Configure Environment

Create a `.env` file in the `backend` directory:

```env
# Database Configuration
DATABASE_URL=mysql+aiomysql://root:YOUR_PASSWORD@localhost:3306/prestige_events
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=YOUR_PASSWORD
DB_NAME=prestige_events

# Security
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000,http://127.0.0.1:8000,http://127.0.0.1:5500,http://localhost:5500

# Debug
DEBUG=True
```

**Important:** Replace `YOUR_PASSWORD` with your actual MySQL root password.

## Step 5: Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, install these packages:

```bash
pip install fastapi uvicorn sqlalchemy aiomysql python-dotenv pydantic pydantic-settings python-jose[cryptography] passlib[bcrypt] python-multipart
```

## Step 6: Test Database Connection

Run the test script:

```bash
cd backend
python tests/test_db_connection.py
```

## Step 7: Start Backend Server

```bash
cd backend
python main.py
```

Or use uvicorn directly:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`
API Documentation: `http://localhost:8000/docs`

## Step 8: Test API Endpoints

### Test Health Check
```bash
curl http://localhost:8000/health
```

### Test Get Events
```bash
curl http://localhost:8000/api/events/
```

### Test Get Single Event
```bash
curl http://localhost:8000/api/events/1
```

## Step 9: Open Frontend

1. Open `frontend/public/index.html` in a browser
2. Or use Live Server extension in VS Code
3. The frontend should now load events from the database

## Sample Login Credentials

From the seed data:

**Admin:**
- Email: `admin@prestige.com`
- Password: `Password123`

**Organizer:**
- Email: `organizer@prestige.com`
- Password: `Password123`

**Attendee:**
- Email: `kofi@example.com`
- Password: `Password123`

## Troubleshooting

### Connection Refused
- Ensure MySQL server is running
- Check if port 3306 is open
- Verify credentials in `.env` file

### Module Not Found
- Activate virtual environment
- Install all dependencies: `pip install -r requirements.txt`

### CORS Errors
- Check that frontend URL is in `ALLOWED_ORIGINS`
- Restart backend server after changing `.env`

### No Events Showing
- Verify database has seed data: `SELECT * FROM events;`
- Check browser console for API errors
- Verify API is running: `http://localhost:8000/docs`

## Database Structure

The database includes:
- **7 Sample Events** (6 approved, 1 pending)
- **6 Sample Users** (1 admin, 2 organizers, 3 attendees)
- **10 Categories**
- **Sample tickets, registrations, payments**
- **Chat messages, polls, badges**

All events have:
- Realistic Ghanaian event details
- High-quality Unsplash images
- Cultural tags for personalization
- Various locations (Accra, Kumasi, Takoradi)
