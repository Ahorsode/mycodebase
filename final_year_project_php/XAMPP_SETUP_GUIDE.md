# XAMPP Setup Guide for Prestige Events

## 🎯 Quick Start with XAMPP

Since you're using XAMPP, follow these simplified steps:

---

## ✅ Step-by-Step Instructions

### **Step 1: Start XAMPP MySQL**

1. Open **XAMPP Control Panel**
   - Usually at: `C:\xampp\xampp-control.exe`

2. Click **"Start"** next to **MySQL**
   - Should turn green and show "Running"
   - Port 3306 should be active

3. *(Optional)* Start **Apache** if you want to use phpMyAdmin
   - Not required for this project, but helpful for database management

---

### **Step 2: Create Database using phpMyAdmin**

1. **Open phpMyAdmin:**
   - URL: http://localhost/phpmyadmin
   - Or click "Admin" next to MySQL in XAMPP Control Panel

2. **Create Database:**
   - Click **"New"** in the left sidebar
   - Database name: `prestige_events`
   - Collation: `utf8mb4_unicode_ci`
   - Click **"Create"**

3. **Import Schema:**
   - Select `prestige_events` database from left sidebar
   - Click **"Import"** tab at the top
   - Click **"Choose File"**
   - Navigate to: `database\schema.sql`
   - Click **"Go"** at the bottom
   - Wait for success message

4. **Import Sample Data (Optional):**
   - Still in Import tab
   - Choose file: `database\seeds.sql`
   - Click **"Go"**
   - This adds sample events for testing

---

### **Step 3: Configure Backend**

1. **Check `backend\.env` file:**
   ```env
   DB_HOST=localhost
   DB_PORT=3306
   DB_NAME=prestige_events
   DB_USER=root
   DB_PASSWORD=
   ```
   
   **IMPORTANT for XAMPP:**
   - Default XAMPP MySQL user: `root`
   - Default XAMPP MySQL password: *(empty/blank)*
   - So `DB_PASSWORD=` should be empty (no value after =)

2. **If you set a MySQL password in XAMPP:**
   - Update `DB_PASSWORD=your_password` in `.env`

---

### **Step 4: Test Database Connection**

```bash
cd backend
php test_db_connection.php
```

**Expected Output:**
```
✓ Successfully connected to MySQL server
✓ Database 'prestige_events' exists
✓ Successfully connected to database 'prestige_events'
✓ Found 8 tables
✓ Users table has X records
✓ Events table has X records
```

---

### **Step 5: Start Backend Server**

**Option A: Use the automated script (RECOMMENDED)**
```bash
START_WITH_XAMPP.bat
```

**Option B: Manual start**
```bash
cd backend\public
php -S localhost:8000
```

**Keep this terminal window open!**

---

### **Step 6: Open Frontend**

**Option A: VS Code Live Server (RECOMMENDED)**
1. Install "Live Server" extension in VS Code
2. Right-click `frontend\public\index.html`
3. Select "Open with Live Server"
4. Opens at: http://127.0.0.1:5500 or http://localhost:5500

**Option B: Direct Browser**
1. Open `frontend\public\index.html` in browser
2. Note: May have CORS issues

---

## 🧪 Verify Everything Works

### Test 1: Check MySQL in XAMPP
- XAMPP Control Panel → MySQL should be green/running

### Test 2: Check phpMyAdmin
- Open: http://localhost/phpmyadmin
- Should see `prestige_events` database in left sidebar

### Test 3: Check Backend API
- Open: http://localhost:8000/health
- Should see: `{"status":"healthy","database":"connected"}`

### Test 4: Check Events API
- Open: http://localhost:8000/api/events
- Should see JSON with events array

### Test 5: Check Frontend
- Open frontend in browser
- Press F12 (Developer Console)
- Should see events loading, no errors

---

## 🔧 XAMPP-Specific Configuration

### Default XAMPP Settings:
```
MySQL Port: 3306
MySQL User: root
MySQL Password: (empty)
phpMyAdmin: http://localhost/phpmyadmin
```

### If You Changed MySQL Port:
Edit `backend\.env`:
```env
DB_PORT=3307  # or whatever port you're using
```

### If You Set MySQL Password:
Edit `backend\.env`:
```env
DB_PASSWORD=your_password
```

---

## 🐛 Common XAMPP Issues

### Issue 1: MySQL Won't Start in XAMPP

**Cause:** Port 3306 is already in use

**Solution:**
1. Open XAMPP Control Panel
2. Click "Config" next to MySQL
3. Select "my.ini"
4. Find line: `port=3306`
5. Change to: `port=3307` (or another free port)
6. Save and restart MySQL
7. Update `backend\.env` with new port

### Issue 2: "Access Denied" Error

**Cause:** Wrong MySQL password

**Solution:**
1. Check XAMPP MySQL password (usually empty)
2. Update `backend\.env`:
   ```env
   DB_PASSWORD=
   ```
   (Leave empty if no password set)

### Issue 3: Database Not Found

**Cause:** Database not created

**Solution:**
1. Open phpMyAdmin: http://localhost/phpmyadmin
2. Create database: `prestige_events`
3. Import: `database\schema.sql`

### Issue 4: Backend Can't Connect

**Cause:** MySQL not running

**Solution:**
1. Open XAMPP Control Panel
2. Start MySQL (click "Start" button)
3. Wait for green "Running" status

### Issue 5: Frontend Shows "Unable to load events"

**Causes & Solutions:**

**A. Backend not running:**
```bash
cd backend\public
php -S localhost:8000
```

**B. MySQL not running:**
- Start MySQL in XAMPP Control Panel

**C. Database empty:**
- Import `database\seeds.sql` in phpMyAdmin

**D. CORS issue:**
- Use VS Code Live Server instead of opening file directly

---

## 📁 File Locations with XAMPP

### XAMPP Installation:
- Default: `C:\xampp\`
- Control Panel: `C:\xampp\xampp-control.exe`
- MySQL Data: `C:\xampp\mysql\data\`
- PHP: `C:\xampp\php\php.exe`

### Project Files:
- Backend: `backend\`
- Frontend: `frontend\public\`
- Database Scripts: `database\`
- Config: `backend\.env`

---

## 🚀 Quick Start Commands

```bash
# 1. Start XAMPP MySQL (via Control Panel GUI)

# 2. Test database connection
cd backend
php test_db_connection.php

# 3. Start backend server
cd backend\public
php -S localhost:8000

# 4. Open frontend with Live Server in VS Code
```

---

## 📊 System Architecture with XAMPP

```
┌─────────────────────────────────────────┐
│         XAMPP Control Panel             │
│  ┌─────────────┐  ┌─────────────┐      │
│  │   MySQL     │  │  phpMyAdmin │      │
│  │  Port 3306  │  │  (optional) │      │
│  └──────┬──────┘  └─────────────┘      │
└─────────┼───────────────────────────────┘
          │
          │ Database Connection
          │
┌─────────▼───────────────────────────────┐
│      PHP Backend Server                 │
│      http://localhost:8000              │
│  ┌──────────────────────────────┐      │
│  │  API Endpoints:              │      │
│  │  - /api/events               │      │
│  │  - /api/auth/login           │      │
│  │  - /api/auth/register        │      │
│  └──────────────────────────────┘      │
└─────────┬───────────────────────────────┘
          │
          │ HTTP Requests (AJAX/Fetch)
          │
┌─────────▼───────────────────────────────┐
│      Frontend (HTML/JS)                 │
│      http://localhost:5500              │
│      (via Live Server)                  │
│  ┌──────────────────────────────┐      │
│  │  - index.html                │      │
│  │  - script.js                 │      │
│  │  - api.js                    │      │
│  └──────────────────────────────┘      │
└─────────────────────────────────────────┘
```

---

## ✅ Final Checklist

- [ ] XAMPP installed
- [ ] MySQL started in XAMPP Control Panel (green)
- [ ] Database `prestige_events` created in phpMyAdmin
- [ ] Schema imported (`database\schema.sql`)
- [ ] Sample data imported (`database\seeds.sql`) - optional
- [ ] `backend\.env` configured with correct credentials
- [ ] Database connection tested (`php test_db_connection.php`)
- [ ] Backend server running (`php -S localhost:8000`)
- [ ] Frontend opened with Live Server
- [ ] Events loading in browser

---

## 🎉 Success Indicators

When everything is working:

1. **XAMPP Control Panel:**
   - MySQL shows green "Running"

2. **phpMyAdmin:**
   - Can see `prestige_events` database
   - Tables have data

3. **Backend Terminal:**
   - Shows: `PHP 8.x Development Server started`
   - No error messages

4. **Browser (http://localhost:8000/health):**
   ```json
   {"status":"healthy","database":"connected"}
   ```

5. **Browser (http://localhost:8000/api/events):**
   ```json
   {
     "events": [...],
     "total": 10,
     "page": 1
   }
   ```

6. **Frontend:**
   - Events display on page
   - No errors in console (F12)
   - Can search and filter events

---

## 📞 Need Help?

If you're still having issues:

1. **Check browser console (F12)** for JavaScript errors
2. **Check backend terminal** for PHP errors
3. **Check XAMPP Control Panel** - MySQL must be running
4. **Test each component separately:**
   - MySQL: phpMyAdmin
   - Backend: http://localhost:8000/health
   - API: http://localhost:8000/api/events
   - Frontend: Browser console

5. **See also:**
   - `TROUBLESHOOTING.md` for general issues
   - `DIAGNOSIS_REPORT.md` for technical details

---

**Ready to start?** Run: `START_WITH_XAMPP.bat`
