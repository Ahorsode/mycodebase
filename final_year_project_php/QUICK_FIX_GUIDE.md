# Quick Fix Guide - Registration & Events Not Working

## 🔴 Problem: Can't Register Users & Events Don't Load

### **Root Cause:**
The backend PHP server is **NOT running**.

---

## ✅ Solution (3 Steps):

### **Step 1: Start MySQL in XAMPP**

1. Open **XAMPP Control Panel**
2. Click **"Start"** next to **MySQL**
3. Wait for it to turn **green**

### **Step 2: Start Backend Server**

Open terminal in project folder and run:

```bash
cd backend\public
php -S localhost:8000
```

**OR use the automated script:**
```bash
START_WITH_XAMPP.bat
```

**Keep the terminal window open!** Don't close it.

### **Step 3: Open Frontend with Live Server**

1. Open VS Code
2. Right-click `frontend\public\index.html`
3. Select **"Open with Live Server"**

---

## 🧪 Verify It's Working:

### **Test 1: Check Backend is Running**
Open in browser: http://localhost:8000/health

Should see:
```json
{"status":"healthy","database":"connected"}
```

### **Test 2: Check Events API**
Open in browser: http://localhost:8000/api/events

Should see JSON with events array.

### **Test 3: Try Registration**
1. Go to: http://localhost:5500/frontend/public/register.html
2. Fill in the form
3. Click "Create Account"
4. Should redirect to login page

---

## 🐛 If Still Not Working:

### **Issue: Backend Won't Start**

**Check if port 8000 is already in use:**
```bash
netstat -ano | findstr :8000
```

**If something is using port 8000, kill it or use different port:**
```bash
cd backend\public
php -S localhost:8001
```

**Then update `frontend/public/api.js`:**
```javascript
const API_CONFIG = {
    BASE_URL: 'http://localhost:8001',  // Change to 8001
    // ...
};
```

### **Issue: MySQL Won't Start in XAMPP**

**Solution 1: Check if port 3306 is in use**
```bash
netstat -ano | findstr :3306
```

**Solution 2: Change MySQL port in XAMPP**
1. XAMPP Control Panel → Config (MySQL) → my.ini
2. Find: `port=3306`
3. Change to: `port=3307`
4. Update `backend\.env`: `DB_PORT=3307`

### **Issue: "Database connection failed"**

**Check backend\.env file:**
```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=prestige_events
DB_USER=root
DB_PASSWORD=          # Should be EMPTY for XAMPP
```

**Verify database exists:**
1. Open phpMyAdmin: http://localhost/phpmyadmin
2. Check if `prestige_events` database exists
3. If not, create it and import `database\schema.sql`

### **Issue: "No events found"**

**Import sample data:**
1. Open phpMyAdmin
2. Select `prestige_events` database
3. Click "Import"
4. Choose `database\seeds.sql`
5. Click "Go"

### **Issue: Registration form submits but nothing happens**

**Open browser console (F12) and check for:**

**1. CORS Error:**
```
Access to fetch at 'http://localhost:8000/api/auth/register' from origin 'file://' has been blocked
```
**Solution:** Use Live Server, don't open HTML files directly

**2. Network Error:**
```
Failed to fetch
```
**Solution:** Backend server is not running. Start it!

**3. 400/500 Error:**
Check the error message in the response. Common issues:
- Missing required fields
- Password too weak
- Username/email already exists

---

## 📋 Complete Startup Checklist:

- [ ] XAMPP MySQL is running (green in control panel)
- [ ] Database `prestige_events` exists
- [ ] Tables imported (`database\schema.sql`)
- [ ] Sample data imported (`database\seeds.sql`) - optional
- [ ] `backend\.env` configured correctly
- [ ] Backend server running on port 8000
- [ ] Terminal window with backend server is open
- [ ] Frontend opened with Live Server (not file://)
- [ ] Browser console shows no errors (F12)

---

## 🔧 Quick Commands:

```bash
# Check if MySQL is running
net start | findstr MySQL

# Check if backend is running
netstat -ano | findstr :8000

# Start backend
cd backend\public
php -S localhost:8000

# Test backend health
curl http://localhost:8000/health

# Test events API
curl http://localhost:8000/api/events

# Run diagnostic
php diagnose_issues.php
```

---

## 📞 Still Having Issues?

### **Run the diagnostic script:**
```bash
php diagnose_issues.php
```

This will check:
- ✅ Backend server status
- ✅ Database connection
- ✅ Tables existence
- ✅ Registration endpoint
- ✅ Events API
- ✅ CORS configuration

### **Check browser console:**
1. Press **F12** in browser
2. Go to **Console** tab
3. Look for red error messages
4. Go to **Network** tab
5. Try to register/load events
6. Check failed requests for details

### **Common Error Messages:**

| Error | Solution |
|-------|----------|
| "Failed to fetch" | Backend not running |
| "CORS policy" | Use Live Server, not file:// |
| "Database connection failed" | Check MySQL and .env |
| "Username already registered" | Use different username |
| "Missing required fields" | Fill all required fields |
| "Password must be at least 8 characters" | Use stronger password |

---

## ✅ Expected Behavior:

### **Registration:**
1. Fill form → Click "Create Account"
2. See "Creating account..." button
3. See "Account created successfully!"
4. Redirect to login page after 2 seconds

### **Events Loading:**
1. Open index.html
2. See "Loading events..." briefly
3. Events appear in grid
4. Can click to view details

---

## 🎯 Pro Tips:

1. **Always keep backend terminal open** while developing
2. **Use Live Server** for frontend (not direct file open)
3. **Check browser console** (F12) for errors
4. **Clear browser cache** if things don't update (Ctrl+Shift+Delete)
5. **Restart backend server** if you change PHP files
6. **Don't close XAMPP** MySQL while testing

---

## 📚 Additional Resources:

- **XAMPP Setup:** See `XAMPP_SETUP_GUIDE.md`
- **Testing:** See `TESTING_GUIDE.md`
- **API Docs:** See `docs/API_DOCS.md`
- **Compatibility:** See `XAMPP_COMPATIBILITY_REPORT.md`
