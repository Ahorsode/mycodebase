# 🔌 JavaScript API Integration Guide

**Date**: October 4, 2025  
**Status**: ✅ Public View Integrated

---

## 📋 What Was Done

### 1. **Created API Utility Module** (`frontend/public/api.js`)

A comprehensive API client that handles all backend communication:

#### Features:
- ✅ **API Configuration** - Centralized endpoint management
- ✅ **Token Management** - JWT token storage and retrieval
- ✅ **User Management** - User session handling
- ✅ **HTTP Client** - Wrapper for fetch API with error handling
- ✅ **Authentication API** - Register, login, logout functions
- ✅ **Events API** - Full CRUD operations for events
- ✅ **Utility Functions** - Date formatting, notifications, loading states

#### Key Components:

```javascript
// API Configuration
API_CONFIG = {
    BASE_URL: 'http://localhost:8000',
    ENDPOINTS: { ... }
}

// Token Management
TokenManager.get()
TokenManager.set(token)
TokenManager.remove()

// User Management
UserManager.get()
UserManager.set(user)
UserManager.isLoggedIn()

// API Client
APIClient.get(endpoint, params)
APIClient.post(endpoint, data)
APIClient.put(endpoint, data)
APIClient.delete(endpoint)

// Auth API
AuthAPI.register(userData)
AuthAPI.login(email, password)
AuthAPI.logout()
AuthAPI.getCurrentUser()

// Events API
EventsAPI.getEvents(filters)
EventsAPI.getEvent(eventId)
EventsAPI.createEvent(eventData)
EventsAPI.updateEvent(eventId, data)
EventsAPI.deleteEvent(eventId)
EventsAPI.searchEvents(query)
```

---

### 2. **Updated Public View Script** (`frontend/public/script.js`)

Completely rewritten to use real API data:

#### Changes:
- ❌ Removed mock/hardcoded event data
- ✅ Added `loadEvents()` - Fetches events from API
- ✅ Added error handling and loading states
- ✅ Updated `renderEvents()` - Uses API response format
- ✅ Updated `searchEvents()` - Calls backend search API
- ✅ Updated `viewEventDetails()` - Fetches single event from API
- ✅ Added proper date/time formatting
- ✅ Added Ghana currency (GH₵) formatting
- ✅ Improved error messages and user feedback

#### Key Functions:

```javascript
// Load events from API on page load
async function loadEvents()

// Render events to DOM
function renderEvents()

// Search events via API
async function searchEvents()

// View event details from API
async function viewEventDetails(eventId)

// Cart management (local)
function addToCart(id, title, price, image)
function updateCartCount()
function updateCartDisplay()
function checkout()
```

---

### 3. **Updated HTML** (`frontend/public/index.html`)

Added script imports in correct order:

```html
<!-- API Integration -->
<script src="api.js"></script>
<script src="script.js"></script>
```

---

## 🎯 How It Works

### Data Flow:

```
User Action (Click/Search)
    ↓
JavaScript Function (script.js)
    ↓
API Call (api.js)
    ↓
FastAPI Backend (localhost:8000)
    ↓
MySQL Database
    ↓
Response back through layers
    ↓
DOM Update (Render to page)
```

### Example: Loading Events

```javascript
// 1. User visits page
document.addEventListener('DOMContentLoaded', async function () {
  await loadEvents();  // Triggers API call
});

// 2. API call
async function loadEvents() {
  const response = await EventsAPI.getEvents({ status: 'approved' });
  allEvents = response.events || [];
  renderEvents();
}

// 3. Backend processes request
GET http://localhost:8000/api/events/?status=approved

// 4. Response received
{
  "total": 7,
  "page": 1,
  "page_size": 10,
  "events": [...]
}

// 5. Events rendered to page
function renderEvents() {
  grid.innerHTML = allEvents.map(event => `...`).join('');
}
```

---

## 🔧 Configuration

### Backend URL

Update in `api.js` if backend runs on different port:

```javascript
const API_CONFIG = {
    BASE_URL: 'http://localhost:8000',  // Change if needed
    ...
};
```

### CORS Settings

Ensure backend `.env` includes frontend URL:

```env
ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:5500,file://
```

---

## 🧪 Testing

### 1. Start Backend

```bash
cd backend
.\venv\Scripts\activate
python main.py
```

Backend runs at: `http://localhost:8000`

### 2. Load Sample Data

```bash
mysql -u root -p prestige_events < database/seeds.sql
```

### 3. Open Frontend

Open `frontend/public/index.html` in browser (use Live Server or file://)

### 4. Check Console

Open browser DevTools (F12) and check:
- Network tab: See API requests
- Console tab: See any errors
- Application tab: Check localStorage for tokens

---

## 🐛 Troubleshooting

### Issue: "Unable to load events"

**Causes:**
- Backend not running
- CORS error
- Database not seeded

**Solutions:**
```bash
# Check backend is running
curl http://localhost:8000/

# Check events endpoint
curl http://localhost:8000/api/events/

# Check CORS in backend/.env
ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:5500,file://
```

### Issue: "Network Error"

**Cause:** Backend URL incorrect

**Solution:** Update `API_CONFIG.BASE_URL` in `api.js`

### Issue: Events not displaying

**Causes:**
- No approved events in database
- API response format mismatch

**Solutions:**
```bash
# Check database has events
mysql -u root -p prestige_events
SELECT * FROM events WHERE approval_status = 'approved';

# Check API response in browser console
```

---

## 📝 Next Steps

### Remaining JavaScript Files to Update:

#### 1. **Organizer Dashboard** (`frontend/organizer/script.js`)
- [ ] Replace mock data with API calls
- [ ] Add event creation form
- [ ] Add event management (edit/delete)
- [ ] Add analytics integration

#### 2. **Admin Dashboard** (`frontend/admin/script3.js`)
- [ ] Replace mock data with API calls
- [ ] Add event approval workflow
- [ ] Add user management
- [ ] Add analytics dashboard

### Additional Features to Implement:

- [ ] Login/Register pages
- [ ] User authentication flow
- [ ] Token refresh mechanism
- [ ] Real-time notifications
- [ ] Payment integration (MoMo)
- [ ] Ticket booking system
- [ ] Event registration
- [ ] Chat functionality

---

## 📚 API Reference

See complete API documentation:
- **[API_DOCS.md](./API_DOCS.md)** - Full API reference
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## ✅ Checklist

### Public View (index.html)
- [x] API utility module created
- [x] Script updated to use API
- [x] HTML updated with script imports
- [x] Error handling added
- [x] Loading states added
- [x] Search functionality integrated
- [x] Event details from API
- [x] Cart management (local)

### Organizer View (organizer/index.html)
- [ ] API integration
- [ ] Event creation
- [ ] Event management
- [ ] Analytics

### Admin View (admin/index3.html)
- [ ] API integration
- [ ] Event approval
- [ ] User management
- [ ] System analytics

---

## 🎓 Learning Resources

- **Fetch API**: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API
- **Async/Await**: https://javascript.info/async-await
- **JWT Tokens**: https://jwt.io/introduction
- **LocalStorage**: https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage

---

**Status**: 🟢 Public View Complete  
**Next**: Organizer & Admin Dashboards  
**Last Updated**: October 4, 2025
