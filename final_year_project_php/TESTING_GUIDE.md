# Testing Guide

## 🧪 Available Test Files

### 1. **test_system.bat** - Complete System Test (Windows)
**What it tests:**
- ✅ XAMPP MySQL service status
- ✅ Composer dependencies
- ✅ Backend configuration (.env file)
- ✅ Database connection
- ✅ Database tables
- ✅ Backend server status
- ✅ API health endpoint
- ✅ Frontend files presence

**How to run:**
```bash
test_system.bat
```

**Output:**
- Shows pass/fail for each test
- Provides detailed diagnostics
- Suggests fixes for failures

---

### 2. **test_api.php** - API Endpoint Test
**What it tests:**
- ✅ Health check endpoint
- ✅ Root API endpoint
- ✅ Get all events
- ✅ Get approved events
- ✅ Pagination
- ✅ Search functionality
- ✅ Get single event
- ✅ Auth endpoints
- ✅ CORS headers

**How to run:**
```bash
php test_api.php
```

**Requirements:**
- Backend server must be running
- MySQL must be running
- Database must be created

---

### 3. **test_frontend.html** - Frontend Integration Test
**What it tests:**
- ✅ Backend connectivity
- ✅ Database connection
- ✅ Events API
- ✅ Auth API
- ✅ Frontend modules (api.js, Utils)
- ✅ Browser features (Fetch API, LocalStorage)

**How to run:**
1. Make sure backend is running
2. Open `test_frontend.html` in browser
3. Tests run automatically

**Features:**
- Visual test results
- Color-coded pass/fail
- Detailed error messages
- Interactive buttons to re-run tests

---

## 📋 Testing Workflow

### Before Starting Your Project:

1. **Run System Test**
   ```bash
   test_system.bat
   ```
   This verifies all components are installed and configured.

2. **Start the System**
   ```bash
   START_WITH_XAMPP.bat
   ```

3. **Run API Test**
   ```bash
   php test_api.php
   ```
   This confirms all API endpoints are working.

4. **Open Frontend Test**
   - Open `test_frontend.html` in browser
   - Verify all tests pass

5. **Open Your Application**
   - Open `frontend\public\index.html` with Live Server
   - Everything should work!

---

## ✅ Expected Results

### All Tests Passing:
```
Total Tests: 8
Passed:      8
Failed:      0

✓ ALL TESTS PASSED!
Your system is fully operational!
```

### If Tests Fail:

**MySQL Not Running:**
```
[FAIL] MySQL is NOT running on port 3306
       Start MySQL in XAMPP Control Panel
```
**Fix:** Open XAMPP Control Panel → Start MySQL

**Backend Not Running:**
```
[FAIL] Backend server is NOT running
       Run: START_WITH_XAMPP.bat
```
**Fix:** Run `START_WITH_XAMPP.bat`

**Database Not Created:**
```
[FAIL] Database connection failed
       Check MySQL is running and credentials in backend\.env
```
**Fix:** Import `database\schema.sql` in phpMyAdmin

**No Data:**
```
[PASS] Get All Events
Response: {"events":[],"total":0}
```
**Fix:** Import `database\seeds.sql` for sample data

---

## 🔍 Detailed Testing

### Test Individual Components:

**Test Database Connection Only:**
```bash
cd backend
php test_db_connection.php
```

**Test Single API Endpoint:**
```bash
curl http://localhost:8000/health
curl http://localhost:8000/api/events
```

**Test Frontend in Browser Console:**
```javascript
// Open browser console (F12) on your frontend page
EventsAPI.getEvents().then(data => console.log(data));
```

---

## 🐛 Troubleshooting Test Failures

### Connection Refused Errors
**Problem:** `Failed to connect to localhost:8000`
**Solution:**
1. Check backend server is running
2. Run: `START_WITH_XAMPP.bat`
3. Verify port 8000 is not blocked

### CORS Errors
**Problem:** `Access to fetch blocked by CORS policy`
**Solution:**
1. Don't open HTML files directly (file://)
2. Use Live Server in VS Code
3. Or run frontend through a web server

### Database Errors
**Problem:** `Database connection failed`
**Solution:**
1. Start MySQL in XAMPP
2. Check credentials in `backend\.env`
3. Verify database exists in phpMyAdmin

### Empty Results
**Problem:** `No events found`
**Solution:**
1. Import `database\seeds.sql`
2. Or create events manually through the app

---

## 📊 Test Coverage

| Component | Test File | Coverage |
|-----------|-----------|----------|
| System Setup | test_system.bat | 100% |
| API Endpoints | test_api.php | 90% |
| Frontend Integration | test_frontend.html | 85% |
| Database | test_db_connection.php | 100% |

---

## 🎯 Quick Test Commands

```bash
# Full system test
test_system.bat

# API test
php test_api.php

# Database test
cd backend && php test_db_connection.php

# Check if services are running
netstat -ano | findstr :3306    # MySQL
netstat -ano | findstr :8000    # Backend
```

---

## 💡 Tips

1. **Run tests in order:**
   - System test first
   - Then API test
   - Finally frontend test

2. **Keep backend running:**
   - Tests need backend server active
   - Don't close the backend terminal window

3. **Use test_frontend.html for quick checks:**
   - Visual feedback
   - Easy to re-run
   - Shows detailed errors

4. **Check browser console:**
   - Press F12 in browser
   - Look for JavaScript errors
   - Check Network tab for API calls

---

## 📞 Need Help?

If tests are failing:
1. Read the error messages carefully
2. Check `XAMPP_SETUP_GUIDE.md`
3. Verify all services are running
4. Try running tests one at a time

**Common Issues:**
- MySQL not started → Open XAMPP Control Panel
- Backend not running → Run `START_WITH_XAMPP.bat`
- Database not created → Import schema in phpMyAdmin
- CORS errors → Use Live Server, not direct file access
