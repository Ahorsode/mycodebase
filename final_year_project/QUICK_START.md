# Quick Start Guide - Prestige Events

## 🚀 Fast Setup (5 Minutes)

### Step 1: Database Setup (2 minutes)
```bash
# Open MySQL Command Line or MySQL Workbench
mysql -u root -p

# Run these commands:
CREATE DATABASE IF NOT EXISTS prestige_events;
USE prestige_events;
SOURCE C:/Users/ahors/Documents/Code base/final_year_project/database/schema.sql;
SOURCE C:/Users/ahors/Documents/Code base/final_year_project/database/seeds.sql;
EXIT;
```

### Step 2: Configure Backend (1 minute)
Create `backend/.env` file:
```env
DATABASE_URL=mysql+aiomysql://root:YOUR_PASSWORD@localhost:3306/prestige_events
SECRET_KEY=your-secret-key-change-this-in-production
DEBUG=True
```
**Replace `YOUR_PASSWORD` with your MySQL password!**

### Step 3: Install Dependencies (1 minute)
```bash
cd backend
pip install fastapi uvicorn sqlalchemy aiomysql python-dotenv pydantic pydantic-settings python-jose[cryptography] passlib[bcrypt]
```

### Step 4: Start Everything (1 minute)
```bash
# From project root
python start_system.py
```

## 🌐 Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| **Main Website** | http://localhost:3000 | Public event browsing |
| **Admin Panel** | http://localhost:3001/index3.html | Event approval |
| **Organizer Panel** | http://localhost:3002/index.html | Create events |
| **API Docs** | http://localhost:8000/docs | API testing |
| **Backend API** | http://localhost:8000 | REST API |

## 🔑 Login Credentials

### Admin
- **Email:** admin@prestige.com
- **Password:** Password123
- **Access:** Full system control

### Organizer
- **Email:** organizer@prestige.com
- **Password:** Password123
- **Access:** Create and manage events

### Attendee
- **Email:** kofi@example.com
- **Password:** Password123
- **Access:** Browse and register for events

## ✅ Verify It's Working

### 1. Check Backend
Open: http://localhost:8000/health
Should see: `{"status":"healthy","database":"connected"}`

### 2. Check Events API
Open: http://localhost:8000/api/events/
Should see: JSON with 6 approved events

### 3. Check Frontend
Open: http://localhost:3000
Should see: Event cards with images from database

### 4. Test Community Button
1. Click "Community" button on any event
2. Should navigate to event-community.html?event_id=X

## 🎯 What's Already Working

✅ **Frontend Features:**
- Event listing from database
- Event images display
- Community chat button
- Search functionality
- Category filtering
- Responsive design

✅ **Backend Features:**
- RESTful API endpoints
- Database connection
- Event CRUD operations
- User authentication
- JWT tokens
- CORS configured

✅ **Database:**
- 7 sample events with images
- 6 users (admin, organizers, attendees)
- 10 categories
- Tickets, payments, registrations
- Chat messages and polls

## 🔧 Common Issues

### "Connection Refused"
**Problem:** Backend not running
**Fix:** 
```bash
cd backend
python main.py
```

### "No Events Showing"
**Problem:** Database not seeded
**Fix:**
```bash
mysql -u root -p prestige_events < database/seeds.sql
```

### "CORS Error"
**Problem:** Frontend URL not allowed
**Fix:** Check backend/config/settings.py has your frontend URL

### "Module Not Found"
**Problem:** Missing dependencies
**Fix:**
```bash
cd backend
pip install -r requirements.txt
```

## 📱 Test on Mobile

1. Find your computer's IP address:
   ```bash
   ipconfig  # Windows
   ```

2. Update API_CONFIG in `frontend/public/api.js`:
   ```javascript
   BASE_URL: 'http://YOUR_IP:8000'
   ```

3. Access from phone: `http://YOUR_IP:3000`

## 🎨 Customize Events

### Add Your Own Event
1. Login as organizer: http://localhost:3002
2. Create new event with details
3. Add image URL (use Unsplash or your own)
4. Submit for approval
5. Login as admin to approve

### Use Your Own Images
Replace Unsplash URLs in database:
```sql
UPDATE events 
SET image = 'https://your-image-url.com/image.jpg' 
WHERE event_id = 1;
```

## 📊 Monitor System

### View Logs
Backend logs appear in terminal where you ran `python main.py`

### Check Database
```bash
mysql -u root -p prestige_events
SELECT * FROM events;
SELECT * FROM users;
```

### API Testing
Use the interactive docs: http://localhost:8000/docs
- Try endpoints
- See request/response formats
- Test authentication

## 🚦 Stop System

### Stop All Services
Press `Ctrl+C` in the terminal running `start_system.py`

### Stop Individual Services
Find and kill processes:
```bash
# Windows
taskkill /F /IM python.exe

# Or close terminal windows
```

## 📚 Next Steps

1. **Read Full Documentation:**
   - `SETUP_DATABASE.md` - Detailed setup
   - `CHANGES_SUMMARY.md` - What changed
   - `README.md` - Project overview

2. **Explore Features:**
   - Browse events on main site
   - Create event as organizer
   - Approve events as admin
   - Test community chat

3. **Customize:**
   - Add your own events
   - Change styling in CSS
   - Add new features
   - Integrate payment gateway

## 🆘 Need Help?

1. Check console for errors (F12 in browser)
2. Check backend logs in terminal
3. Verify database has data: `SELECT * FROM events;`
4. Ensure all services are running
5. Check `.env` file configuration

## 🎉 Success Checklist

- [ ] Database created and seeded
- [ ] Backend running on port 8000
- [ ] Frontend accessible on port 3000
- [ ] Events loading from database
- [ ] Images displaying correctly
- [ ] Community button working
- [ ] Can login with test accounts
- [ ] API docs accessible

**If all checked, you're ready to go! 🚀**
