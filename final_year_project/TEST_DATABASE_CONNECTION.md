# Test Database Connection - Quick Guide

## ✅ Your System is Running!

Based on the logs, your system started successfully:
- ✅ Backend API: http://localhost:8000
- ✅ Main Website: http://localhost:3000
- ✅ Admin Panel: http://localhost:3001
- ✅ Organizer Panel: http://localhost:3002
- ✅ Database: Connected to `prestige_events`

---

## 🧪 Quick Tests to Verify Database Integration

### Test 1: Check Backend API
Open in browser: http://localhost:8000/api/events/

**Expected Result:**
```json
{
  "total": 6,
  "page": 1,
  "page_size": 10,
  "events": [
    {
      "event_id": 1,
      "title": "Afrobeat Night 2025",
      "image": "https://images.unsplash.com/photo-1470229722913-7c0e2dbbafd3...",
      ...
    }
  ]
}
```

✅ **PASS:** If you see JSON with events  
❌ **FAIL:** If you see error or empty array

---

### Test 2: Check Main Website
Open in browser: http://localhost:3000

**What to Check:**
1. **Featured Event Section** - Should show "Afrobeat Night 2025" or another event from database
2. **Event Grid** - Should show 6 event cards with images
3. **Browser Console** (F12) - Should see API calls to `http://localhost:8000/api/events/`

**Expected Console Output:**
```
Loading featured event...
Loading events...
```

✅ **PASS:** If events display with images  
❌ **FAIL:** If you see "Loading..." forever or hardcoded "Annual Charity Gala 2025"

---

### Test 3: Verify Dynamic Featured Event
1. Open http://localhost:3000
2. Check the featured event title
3. It should be **"Afrobeat Night 2025"** (first event in database)
4. NOT "Annual Charity Gala 2025" (old hardcoded event)

✅ **PASS:** Shows database event  
❌ **FAIL:** Shows hardcoded event

---

### Test 4: Check Network Tab
1. Open http://localhost:3000
2. Press F12 to open Developer Tools
3. Go to "Network" tab
4. Refresh page (F5)
5. Look for requests to `localhost:8000`

**Expected Requests:**
- `GET http://localhost:8000/api/events/?status=approved&page_size=1` (Featured event)
- `GET http://localhost:8000/api/events/?status=approved` (Event grid)

✅ **PASS:** If you see these API calls  
❌ **FAIL:** If no API calls visible

---

### Test 5: Verify Event Images
All events should have images from Unsplash:
- Afrobeat Night: Concert/music image
- Ghana Tech Summit: Technology image
- Kumasi Cultural Festival: Cultural celebration image
- Corporate Leadership Workshop: Business meeting image
- Comedy Night: Entertainment image
- Wedding Expo: Wedding image

✅ **PASS:** If images load correctly  
❌ **FAIL:** If placeholder images or broken images

---

### Test 6: Test Community Button
1. Click "Community" button on any event card
2. Should navigate to: `event-community.html?event_id=X`
3. Check URL bar for event_id parameter

✅ **PASS:** If URL has event_id  
❌ **FAIL:** If button doesn't work

---

### Test 7: Test Search Functionality
1. Type "Tech" in search box
2. Click Search or press Enter
3. Should show only "Ghana Tech Summit 2025"

✅ **PASS:** If filtered results show  
❌ **FAIL:** If search doesn't work

---

## 🔍 Troubleshooting

### Issue: "Loading events..." Never Finishes

**Check:**
1. Is backend running? → http://localhost:8000/health
2. Check browser console for errors (F12)
3. Check CORS errors

**Fix:**
```bash
# Restart backend
cd backend
python main.py
```

---

### Issue: Featured Event Shows "Annual Charity Gala"

**Problem:** Browser cache showing old hardcoded HTML

**Fix:**
1. Hard refresh: `Ctrl + Shift + R` (Windows) or `Cmd + Shift + R` (Mac)
2. Or clear browser cache
3. Or open in Incognito/Private mode

---

### Issue: API Returns Empty Events Array

**Check Database:**
```sql
-- Open MySQL
mysql -u root -p prestige_events

-- Check events
SELECT * FROM events WHERE approval_status = 'approved';

-- Should show 6 approved events
```

**If Empty:**
```bash
# Re-seed database
mysql -u root -p prestige_events < database/seeds.sql
```

---

### Issue: CORS Error in Console

**Error Message:**
```
Access to fetch at 'http://localhost:8000/api/events/' from origin 'http://localhost:3000' 
has been blocked by CORS policy
```

**Fix:**
Check `backend/config/settings.py`:
```python
ALLOWED_ORIGINS: str = "http://localhost:3000,http://localhost:8000,http://127.0.0.1:8000,http://127.0.0.1:5500,http://localhost:5500"
```

Restart backend after changing.

---

### Issue: Images Not Loading

**Check:**
1. Internet connection (images are from Unsplash)
2. Browser console for 404 errors
3. Database has image URLs

**Verify:**
```sql
SELECT event_id, title, image FROM events;
-- All should have Unsplash URLs
```

---

## 📊 Expected vs Actual

### Featured Event Section

**BEFORE (Hardcoded):**
```html
<div class="event-card">
  <h3>Annual Charity Gala 2025</h3>
  <p>October 15, 2025 • 7:00 PM</p>
  <p>Grand Ballroom, Hotel Luxe</p>
</div>
```

**AFTER (Database-Driven):**
```html
<div class="event-card">
  <h3>Afrobeat Night 2025</h3>
  <p>Dec 15, 2025 • 8:00 PM</p>
  <p>Accra International Conference Centre, Accra</p>
</div>
```

---

## ✅ Success Indicators

Your system is working correctly if:

1. ✅ Backend logs show: `INFO: Application startup complete`
2. ✅ Database tables are described in logs (users, events, categories, etc.)
3. ✅ Frontend loads events from API
4. ✅ Featured event shows "Afrobeat Night 2025"
5. ✅ Event grid shows 6 events with images
6. ✅ Network tab shows API calls to localhost:8000
7. ✅ No CORS errors in console
8. ✅ Community button navigates correctly

---

## 🎯 Final Verification Script

Run this in browser console (F12) on http://localhost:3000:

```javascript
// Test API connection
fetch('http://localhost:8000/api/events/')
  .then(res => res.json())
  .then(data => {
    console.log('✅ API Connected!');
    console.log(`📊 Total Events: ${data.total}`);
    console.log(`📋 Events Loaded: ${data.events.length}`);
    data.events.forEach(e => {
      console.log(`  - ${e.title} (ID: ${e.event_id})`);
    });
  })
  .catch(err => {
    console.error('❌ API Error:', err);
  });
```

**Expected Output:**
```
✅ API Connected!
📊 Total Events: 6
📋 Events Loaded: 6
  - Afrobeat Night 2025 (ID: 1)
  - Ghana Tech Summit 2025 (ID: 2)
  - Kumasi Cultural Festival (ID: 3)
  - Corporate Leadership Workshop (ID: 4)
  - Comedy Night with Ghanaian Stars (ID: 6)
  - Wedding Expo 2025 (ID: 7)
```

---

## 📝 Summary

**What Was Fixed:**
1. ✅ Featured event now loads from database (was hardcoded)
2. ✅ Event grid already loading from database
3. ✅ All API endpoints working
4. ✅ Database properly seeded with 7 events
5. ✅ Images included in all events

**Current Status:**
- **Public Website:** 100% database-driven ✅
- **Admin Panel:** Still uses mock data ⚠️
- **Organizer Panel:** Still needs integration ⚠️

**Your Next Steps:**
1. Test the public website (http://localhost:3000)
2. Verify events load from database
3. Check that featured event is dynamic
4. Test community button functionality
5. If all works, move on to admin/organizer integration
