# Prestige Events - Startup Guide

## Prerequisites
- ✅ XAMPP installed and running
- ✅ MySQL service started in XAMPP
- ✅ Python 3.8+ installed
- ✅ All dependencies installed

## Quick Start

### 1. Create Environment File
Create a `.env` file in the `backend` directory with the following content:

```env
# XAMPP MySQL Database Configuration
DATABASE_URL=mysql+aiomysql://root:@localhost:3306/prestige_events
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=prestige_events

# Application Settings
APP_NAME=Prestige Events API
APP_VERSION=1.0.0
DEBUG=True

# Security
SECRET_KEY=your-secret-key-here-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000

# MoMo Payment (optional)
MOMO_API_KEY=
MOMO_API_SECRET=
MOMO_CALLBACK_URL=
```

### 2. Start XAMPP
1. Open XAMPP Control Panel
2. Start **Apache** and **MySQL** services
3. Verify MySQL is running on port 3306

### 3. Start the Backend API
```bash
# Navigate to backend directory
cd backend

# Install dependencies (if not already done)
pip install -r requirements.txt

# Start the server
python start.py
```

### 4. Access Your Application
- **API Server**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## Database Status
✅ **Database**: `prestige_events` exists and is connected
✅ **Tables**: 18 tables already created and ready
✅ **Connection**: Working with XAMPP MySQL

## Available Tables
- analytics_logs
- badges
- categories
- chat_messages
- events
- event_community_access
- guest_event_tracking
- guest_sessions
- login_logs
- payments
- polls
- poll_responses
- promotions
- registrations
- tickets
- users
- user_badges
- user_preferences

## Troubleshooting

### If you get "Field required" errors:
- Make sure you created the `.env` file in the `backend` directory
- Check that the `.env` file has the correct content above

### If you get database connection errors:
- Make sure XAMPP MySQL is running
- Check that the `prestige_events` database exists in phpMyAdmin
- Verify the database credentials in your `.env` file

### If you get import errors:
- Make sure you're in the `backend` directory
- Install missing dependencies: `pip install -r requirements.txt`

## Next Steps
1. Create the `.env` file
2. Start XAMPP services
3. Run `python start.py`
4. Open http://localhost:8000/docs to see the API documentation
