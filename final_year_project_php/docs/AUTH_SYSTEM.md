# 🔐 Authentication & Guest Mode System

**Complete authentication system with login, signup, and guest modes**

---

## 📋 Overview

The system supports three user types with different access levels:

1. **Public Users (Attendees)** - Browse and buy tickets
2. **Organizers** - Create and manage events
3. **Admins** - Full system access

Each type can use:
- ✅ **Full Account** - Complete access with data persistence
- ✅ **Guest Mode** - Limited access without registration

---

## 🎯 Features

### Full Account Features

| Feature | Public User | Organizer | Admin |
|---------|-------------|-----------|-------|
| Browse Events | ✅ | ✅ | ✅ |
| Buy Tickets | ✅ | ✅ | ✅ |
| Create Events | ❌ | ✅ | ✅ |
| Manage Events | ❌ | ✅ (own) | ✅ (all) |
| Approve Events | ❌ | ❌ | ✅ |
| View Analytics | ❌ | ✅ (own) | ✅ (all) |
| User Management | ❌ | ❌ | ✅ |

### Guest Mode Features

#### **Public Guest Mode**
- ✅ Browse all events
- ✅ Buy tickets (unlimited)
- ❌ Create events
- ❌ Save preferences
- ⏰ **No expiry** - Can use indefinitely

#### **Organizer Guest Mode**
- ✅ Browse events
- ✅ Create **ONE event** (trial)
- ✅ Manage that event
- ✅ View analytics for that event
- ❌ Buy tickets
- ⏰ **Expires when event ends**

---

## 📁 Files Created

### Authentication Pages
```
frontend/public/
├── login.html          # Login page with guest option
├── register.html       # Registration with role selection
├── auth-ui.js          # User menu & UI management
└── guest-manager.js    # Guest mode logic & restrictions
```

### Updated Files
```
frontend/public/
├── index.html          # Added user menu
├── script.js           # Added guest checks
└── api.js              # Already has auth functions
```

---

## 🔄 User Flows

### 1. **Registration Flow**

```
User visits register.html
    ↓
Select Role (Attendee/Organizer)
    ↓
Fill form (username, email, password, etc.)
    ↓
Submit → API call to /api/auth/register
    ↓
Success → Redirect to login.html
    ↓
Login → Redirect to appropriate dashboard
```

### 2. **Login Flow**

```
User visits login.html
    ↓
Enter email & password
    ↓
Submit → API call to /api/auth/login/json
    ↓
Receive JWT token
    ↓
Store token in localStorage
    ↓
Redirect based on role:
  - Admin → /admin/index3.html
  - Organizer → /organizer/index.html
  - Attendee → /public/index.html
```

### 3. **Guest Mode Flow (Public)**

```
User clicks "Continue as Guest"
    ↓
Set guestMode = true
Set guestType = 'public'
    ↓
Redirect to index.html
    ↓
Show guest banner
    ↓
Can browse & buy tickets
    ↓
Prompted to sign up at checkout
```

### 4. **Guest Mode Flow (Organizer)**

```
User clicks "Continue as Guest" (on register)
    ↓
Set guestMode = true
Set guestType = 'organizer'
    ↓
Redirect to /organizer/index.html
    ↓
Show guest banner
    ↓
Can create ONE event
    ↓
After event created:
  - Can manage that event
  - Can view analytics
  - Session ends when event ends
    ↓
Prompted to sign up for more events
```

---

## 💾 Data Storage

### LocalStorage Keys

```javascript
// Authentication
'access_token'          // JWT token
'user'                  // User object {user_id, email, role}

// Guest Mode
'guestMode'             // 'true' or null
'guestType'             // 'public' or 'organizer'
'guestStartTime'        // ISO timestamp
'guestEventId'          // Event ID (organizer only)
'guestEventCreated'     // 'true' or 'false'
'guestEventEnded'       // 'true' or 'false'
```

---

## 🔧 API Integration

### Authentication Endpoints

```javascript
// Register
POST /api/auth/register
Body: {
  username, email, password, role,
  full_name, phone, location
}

// Login
POST /api/auth/login/json
Body: { email, password }
Response: { access_token, token_type }

// Token stored in Authorization header
Authorization: Bearer <token>
```

---

## 🎨 UI Components

### User Menu (Authenticated)

```
┌─────────────────────┐
│ 👤 user@email.com   │
│ ROLE: attendee      │
├─────────────────────┤
│ 📊 Dashboard        │
│ 🎫 My Tickets       │
├─────────────────────┤
│ 🚪 Logout           │
└─────────────────────┘
```

### Guest Banner

```
┌──────────────────────────────────────────────────┐
│ 👤 Guest Mode: You can browse and buy tickets.  │
│ Sign up for full features!  [Sign Up] [Login] [✕]│
└──────────────────────────────────────────────────┘
```

### Upgrade Prompt (Guest)

```
┌─────────────────────────┐
│         🎉              │
│  Upgrade Your Account   │
│                         │
│  Sign up to purchase    │
│  tickets!               │
│                         │
│  [Sign Up] [Maybe Later]│
└─────────────────────────┘
```

---

## 🔒 Security Features

### Password Requirements
- ✅ Minimum 8 characters
- ✅ At least 1 digit
- ✅ At least 1 uppercase letter
- ✅ At least 1 lowercase letter
- ✅ Strength indicator (Weak/Medium/Strong)

### Token Management
- ✅ JWT tokens stored in localStorage
- ✅ Auto-redirect on 401 Unauthorized
- ✅ Token included in all authenticated requests
- ✅ Logout clears all auth data

### Guest Mode Security
- ✅ Restrictions enforced client-side
- ✅ Backend validation required (TODO)
- ✅ Session tracking
- ✅ Automatic prompts for upgrade

---

## 🧪 Testing

### Test Accounts (from seeds.sql)

```javascript
// Admin
Email: admin@prestige.com
Password: Password123

// Organizer
Email: organizer@prestige.com
Password: Password123

// Attendee
Email: kofi@example.com
Password: Password123
```

### Test Guest Mode

**Public Guest:**
```
1. Go to login.html
2. Click "Continue as Guest"
3. Browse events ✓
4. Add to cart ✓
5. Try checkout → Prompted to sign up ✓
```

**Organizer Guest:**
```
1. Go to register.html
2. Select "Organize Events"
3. Click "Continue as Guest"
4. Create one event ✓
5. Try to create another → Prompted to sign up ✓
```

---

## 📝 Usage Examples

### Check if User is Authenticated

```javascript
if (AuthAPI.isAuthenticated()) {
    const user = AuthAPI.getCurrentUser();
    console.log(`Logged in as: ${user.email}`);
}
```

### Check Guest Mode

```javascript
if (GuestManager.isGuestMode()) {
    const type = GuestManager.getGuestType();
    console.log(`Guest mode: ${type}`);
}
```

### Check Access Before Action

```javascript
// Before buying tickets
if (!GuestManager.checkAccess('buyTickets')) {
    // Will show upgrade prompt if restricted
    return;
}

// Before creating event
if (!GuestManager.checkAccess('createEvents')) {
    // Will show upgrade prompt if restricted
    return;
}
```

### Logout

```javascript
AuthAPI.logout(); // Clears token, redirects to home
```

### Clear Guest Mode

```javascript
GuestManager.clearGuestMode();
```

---

## 🚀 Next Steps

### Backend Integration Needed

1. **Guest Session Validation**
   - Create guest session tokens
   - Validate guest restrictions server-side
   - Track guest event creation

2. **Event End Detection**
   - Webhook/cron to mark events as ended
   - Notify organizer guests when session expires

3. **Rate Limiting**
   - Limit guest actions (e.g., 10 tickets per session)
   - Prevent abuse

### Frontend Enhancements

1. **Organizer Dashboard**
   - Add guest mode support
   - Show event creation limit
   - Display session expiry

2. **Admin Dashboard**
   - Add guest mode support
   - View guest sessions
   - Analytics on guest conversions

3. **Additional Pages**
   - Forgot password
   - Email verification
   - Profile settings
   - My tickets page

---

## 📊 Guest Mode Limitations Summary

| Action | Public Guest | Organizer Guest | Full Account |
|--------|--------------|-----------------|--------------|
| Browse Events | ✅ Unlimited | ✅ Unlimited | ✅ Unlimited |
| Buy Tickets | ✅ Unlimited | ❌ Not allowed | ✅ Unlimited |
| Create Events | ❌ Not allowed | ✅ 1 event only | ✅ Unlimited |
| Manage Events | ❌ Not allowed | ✅ Own event | ✅ All own events |
| View Analytics | ❌ Not allowed | ✅ Own event | ✅ All own events |
| Save Preferences | ❌ Not allowed | ❌ Not allowed | ✅ Yes |
| Session Duration | ♾️ No expiry | ⏰ Until event ends | ♾️ No expiry |

---

## 🎓 Key Functions Reference

### AuthAPI (api.js)
```javascript
AuthAPI.register(userData)
AuthAPI.login(email, password)
AuthAPI.logout()
AuthAPI.isAuthenticated()
AuthAPI.getCurrentUser()
```

### GuestManager (guest-manager.js)
```javascript
GuestManager.isGuestMode()
GuestManager.getGuestType()
GuestManager.setGuestMode(type)
GuestManager.clearGuestMode()
GuestManager.checkAccess(action)
GuestManager.getLimitations()
GuestManager.showBanner()
GuestManager.promptUpgrade(message)
```

### UI Functions (auth-ui.js)
```javascript
renderUserMenu()
toggleUserDropdown()
goToDashboard()
handleLogout()
```

---

**Status**: ✅ **Complete**  
**Files Created**: 4 new files  
**Files Updated**: 3 files  
**Ready for**: Testing & Backend Integration

