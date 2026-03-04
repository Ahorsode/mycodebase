# 🚀 Prestige Events - Complete Setup Guide

## Overview

Your project now has:
- ✅ **Fixed SQL schema** (syntax error corrected)
- ✅ **Complete FastAPI backend** with authentication & events
- ✅ **3 Frontend interfaces** (Public, Organizer, Admin)
- ✅ **Database models** for all 14 tables

## 📦 What Was Created

### Backend Structure
```
backend/
├── config/          # Database & settings
├── models/          # 14 SQLAlchemy models (User, Event, Ticket, etc.)
├── schemas/         # Pydantic validation schemas
├── routes/          # API endpoints (auth, events)
├── utils/           # Security & dependencies
├── main.py          # FastAPI app entry point
├── requirements.txt # Python dependencies
└── .env.example     # Environment template
```

## 🎯 Step-by-Step Setup

### 1️⃣ Install MySQL (if not installed)

**Download**: https://dev.mysql.com/downloads/installer/

Or use XAMPP/WAMP which includes MySQL.

### 2️⃣ Create Database

Open MySQL command line or phpMyAdmin:

```sql
CREATE DATABASE prestige_events CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3️⃣ Run Database Schema

```bash
# Navigate to project root
cd "c:\Users\ahors\Documents\Code base\final_year_project"

# Run schema (replace 'root' and password as needed)
mysql -u root -p prestige_events < schema.sql
```

### 4️⃣ Setup Python Backend

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env
```

### 5️⃣ Configure Environment

Edit `backend\.env`:

```env
# Update these values
DATABASE_URL=mysql+aiomysql://root:YOUR_MYSQL_PASSWORD@localhost:3306/prestige_events
DB_PASSWORD=YOUR_MYSQL_PASSWORD
SECRET_KEY=YOUR_GENERATED_SECRET_KEY
```

**Generate SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 6️⃣ Start Backend Server

```bash
# Make sure you're in backend/ with venv activated
python main.py
```

Server will start at: **http://localhost:8000**

### 7️⃣ Test API

Open browser: **http://localhost:8000/docs**

You'll see interactive API documentation (Swagger UI).

### 8️⃣ Connect Frontend

Update your frontend JavaScript files to use the API:

**Example in `index2.js`:**

```javascript
// Replace mock data with API calls
const API_BASE = 'http://localhost:8000/api';

async function fetchEvents() {
    const response = await fetch(`${API_BASE}/events/`);
    const data = await response.json();
    return data.events;
}

async function login(email, password) {
    const response = await fetch(`${API_BASE}/auth/login/json`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password })
    });
    const data = await response.json();
    localStorage.setItem('token', data.access_token);
    return data;
}
```

## 🧪 Quick Test

### 1. Register a User

```bash
curl -X POST "http://localhost:8000/api/auth/register" ^
  -H "Content-Type: application/json" ^
  -d "{\"username\":\"admin\",\"email\":\"admin@prestige.com\",\"password\":\"Admin123\",\"role\":\"admin\",\"full_name\":\"Admin User\",\"location\":\"Accra\"}"
```

### 2. Login

```bash
curl -X POST "http://localhost:8000/api/auth/login/json" ^
  -H "Content-Type: application/json" ^
  -d "{\"email\":\"admin@prestige.com\",\"password\":\"Admin123\"}"
```

Copy the `access_token` from response.

### 3. Create Event

```bash
curl -X POST "http://localhost:8000/api/events/" ^
  -H "Content-Type: application/json" ^
  -H "Authorization: Bearer YOUR_TOKEN_HERE" ^
  -d "{\"title\":\"Tech Conference 2025\",\"description\":\"Annual technology conference in Accra\",\"date\":\"2025-12-15\",\"time\":\"09:00:00\",\"venue\":\"Accra International Conference Centre\",\"location\":\"Accra\",\"capacity\":500,\"category_id\":1}"
```

## 📱 Frontend Setup

Your frontends are ready but need API integration:

### Public View (index2.html)
- Open in browser via Live Server or file://
- Update `index2.js` to fetch events from API

### Organizer Dashboard (Organizer/index.html)
- Login as organizer
- Create/manage events
- View analytics

### Admin Dashboard (admin/index3.html)
- Login as admin
- Approve/reject events
- Manage users

## 🔧 Common Issues

### Port Already in Use
```bash
# Change port in main.py or:
uvicorn main:app --port 8001
```

### MySQL Connection Error
- Verify MySQL is running
- Check credentials in `.env`
- Ensure database exists

### CORS Errors
Add your frontend URL to `ALLOWED_ORIGINS` in `.env`:
```env
ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:5500,file://
```

## 📋 Next Development Steps

### Phase 1: Core Integration (Week 1)
1. ✅ Backend setup (DONE)
2. Create login/register pages
3. Connect frontend to auth API
4. Implement token storage

### Phase 2: Event Features (Week 2)
1. Implement ticket routes
2. Add registration endpoints
3. Create event detail pages
4. Build checkout flow

### Phase 3: Payments (Week 3)
1. Integrate MTN MoMo API
2. Add payment verification
3. Implement refund logic
4. Test transactions

### Phase 4: Social Features (Week 4)
1. WebSocket chat implementation
2. Polls functionality
3. Badge system
4. User profiles

### Phase 5: Polish (Week 5)
1. Error handling
2. Loading states
3. Responsive design
4. Testing

## 🎓 Learning Resources

- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **SQLAlchemy**: https://docs.sqlalchemy.org/
- **JWT Auth**: https://jwt.io/introduction
- **MySQL**: https://dev.mysql.com/doc/

## 🆘 Getting Help

1. Check API docs: http://localhost:8000/docs
2. Review backend logs in terminal
3. Check browser console for frontend errors
4. Verify database tables exist: `SHOW TABLES;`

## ✅ Verification Checklist

- [ ] MySQL installed and running
- [ ] Database `prestige_events` created
- [ ] Schema executed successfully
- [ ] Python 3.9+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] `.env` file configured
- [ ] Backend server starts without errors
- [ ] Can access http://localhost:8000/docs
- [ ] Can register a test user
- [ ] Can login and receive token

---

**You're all set! Start the backend and begin integrating your frontend.** 🎉
