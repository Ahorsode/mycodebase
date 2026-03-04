# 💬 Event Community System

**Complete chat room, polls, and community features for events**

---

## ✅ What Was Built

### **1. Frontend Components**
- ✅ `event-community.html` - Full community interface
- ✅ `event-community.js` - Chat, polls, and member management
- ✅ Beautiful, responsive UI with real-time updates

### **2. Database Schema Updates**
- ✅ Enhanced `chat_messages` table with pinning & soft delete
- ✅ Enhanced `polls` table with active status
- ✅ New `event_community_access` table for access control
- ✅ Performance indexes for community features

---

## 🎯 Key Features

### **Chat Room** 💬
- ✅ Real-time messaging
- ✅ Pinned messages (organizer only)
- ✅ Message deletion (author or organizer)
- ✅ Organizer badge display
- ✅ Time stamps ("2h ago", "Just now")
- ✅ Auto-scroll to latest messages
- ✅ Guest user support

### **Polls** 📊
- ✅ Create polls (organizer only)
- ✅ Multiple choice options (up to 10)
- ✅ Real-time vote counting
- ✅ Percentage display with progress bars
- ✅ Close/reopen polls (organizer)
- ✅ One vote per user
- ✅ Visual results

### **Access Control** 🔒
- ✅ Organizer access (full control)
- ✅ Ticket holders access (purchased tickets)
- ✅ Guest access (with purchased tickets)
- ✅ Access tracking and logging

### **Organizer Powers** 👑
- ✅ Pin/unpin messages
- ✅ Delete any message
- ✅ Create polls
- ✅ Close/reopen polls
- ✅ Organizer badge display

---

## 📊 Database Schema

### **Enhanced chat_messages Table**
```sql
CREATE TABLE chat_messages (
    message_id INT PRIMARY KEY,
    event_id INT NOT NULL,
    user_id INT NOT NULL,
    guest_session_id INT,  -- For guests
    message TEXT NOT NULL,
    is_pinned BOOLEAN DEFAULT FALSE,  -- ⭐ NEW
    pinned_by INT,  -- ⭐ NEW
    pinned_at TIMESTAMP,  -- ⭐ NEW
    is_deleted BOOLEAN DEFAULT FALSE,  -- ⭐ NEW (soft delete)
    deleted_by INT,  -- ⭐ NEW
    deleted_at TIMESTAMP,  -- ⭐ NEW
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### **Enhanced polls Table**
```sql
CREATE TABLE polls (
    poll_id INT PRIMARY KEY,
    event_id INT NOT NULL,
    question VARCHAR(255) NOT NULL,
    options JSON NOT NULL,
    created_by INT NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,  -- ⭐ NEW
    total_votes INT DEFAULT 0,  -- ⭐ NEW
    created_at TIMESTAMP,
    closed_at TIMESTAMP  -- ⭐ NEW
);
```

### **New event_community_access Table**
```sql
CREATE TABLE event_community_access (
    access_id INT PRIMARY KEY,
    event_id INT NOT NULL,
    user_id INT,  -- NULL for guests
    guest_session_id INT,  -- NULL for users
    access_granted_at TIMESTAMP,
    access_type ENUM('organizer', 'ticket_holder', 'guest'),
    last_active TIMESTAMP
);
```

---

## 🎨 UI Components

### **Layout**
```
┌─────────────┬──────────────────────────────┐
│  Sidebar    │  Main Content                │
│             │                              │
│  Event Info │  📌 Pinned Messages          │
│  ───────    │  ─────────────────           │
│  💬 Chat    │                              │
│  📊 Polls   │  Chat Messages               │
│  👥 Members │  ↓ ↓ ↓                       │
│             │                              │
│  Online: 25 │  [Type message...]  [Send]   │
└─────────────┴──────────────────────────────┘
```

### **Message Display**
```
┌──────────────────────────────────────┐
│ 👤 Kwame Mensah [ORGANIZER] 2h ago  │
│ Welcome to the event community!      │
│ 📌 Pin  🗑️ Delete                    │
└──────────────────────────────────────┘
```

### **Poll Display**
```
┌──────────────────────────────────────┐
│ What time for after-party?  [Active] │
│                                      │
│ 10:00 PM  ████████░░ 45%  15 votes  │
│ 11:00 PM  ██████░░░░ 36%  12 votes  │
│ 12:00 AM  ████░░░░░░ 19%   6 votes  │
│                                      │
│ 33 total votes • Created by Kwame    │
│                        [Close Poll]  │
└──────────────────────────────────────┘
```

---

## 🔄 User Flows

### **Access Community**
```
1. User purchases ticket OR is organizer
   ↓
2. Access granted to event_community_access
   ↓
3. Click "Community" on event page
   ↓
4. Redirected to event-community.html?eventId=X
   ↓
5. System checks access
   ↓
6. Load chat messages and polls
   ↓
7. Real-time updates every 5 seconds
```

### **Send Message**
```
1. Type message in input
   ↓
2. Press Enter or click Send
   ↓
3. POST to /api/events/{id}/messages
   ↓
4. Message saved to database
   ↓
5. Message appears in chat
   ↓
6. Other users see it on next update
```

### **Pin Message (Organizer)**
```
1. Hover over message
   ↓
2. Click "📌 Pin"
   ↓
3. PATCH /api/events/{id}/messages/{msgId}/pin
   ↓
4. is_pinned = TRUE, pinned_by = organizer_id
   ↓
5. Message moves to pinned section
   ↓
6. Highlighted with gold border
```

### **Create Poll (Organizer)**
```
1. Click "Create Poll" button
   ↓
2. Modal opens
   ↓
3. Enter question and options (2-10)
   ↓
4. Click "Create Poll"
   ↓
5. POST /api/events/{id}/polls
   ↓
6. Poll saved to database
   ↓
7. Switch to polls tab
   ↓
8. Poll appears for all users
```

### **Vote on Poll**
```
1. Click on poll option
   ↓
2. POST /api/events/{id}/polls/{pollId}/vote
   ↓
3. Check if user already voted
   ↓
4. Save to poll_responses
   ↓
5. Increment vote count
   ↓
6. Recalculate percentages
   ↓
7. Update progress bars
```

---

## 💾 Data Structures

### **Message Object**
```javascript
{
  message_id: 1,
  user_id: 2,
  user_name: "Kwame Mensah",
  is_organizer: true,
  message: "Welcome everyone!",
  timestamp: "2025-10-04T12:00:00Z",
  is_pinned: true,
  pinned_by: 2,
  pinned_at: "2025-10-04T12:30:00Z"
}
```

### **Poll Object**
```javascript
{
  poll_id: 1,
  question: "What time for after-party?",
  options: [
    { text: "10:00 PM", votes: 15, percentage: 45 },
    { text: "11:00 PM", votes: 12, percentage: 36 },
    { text: "12:00 AM", votes: 6, percentage: 19 }
  ],
  total_votes: 33,
  created_by: "Kwame Mensah",
  created_at: "2025-10-04T10:00:00Z",
  is_active: true,
  user_voted: false
}
```

---

## 🔧 Key Functions

### **Chat Functions**
```javascript
// Load messages from API
loadMessages()

// Render messages to DOM
renderMessages()

// Send new message
sendMessage()

// Pin message (organizer)
pinMessage(messageId)

// Unpin message (organizer)
unpinMessage(messageId)

// Delete message
deleteMessage(messageId)
```

### **Poll Functions**
```javascript
// Load polls from API
loadPolls()

// Render polls to DOM
renderPolls()

// Vote on poll
votePoll(pollId, optionIndex)

// Create poll (organizer)
submitPoll(event)

// Close/reopen poll (organizer)
closePoll(pollId)
```

### **Access Control**
```javascript
// Check if user has access
checkAccess()

// Check if user is organizer
isOrganizer

// Show/hide organizer controls
document.getElementById('organizerControls').classList.add('active')
```

---

## 🧪 Testing

### **Test Chat**
```
1. Open event-community.html?eventId=1
2. Type message: "Hello everyone!"
3. Press Enter
4. Message should appear in chat
5. Check timestamp shows "Just now"
```

### **Test Pin Message (Organizer)**
```
1. Login as organizer
2. Hover over any message
3. Click "📌 Pin"
4. Message should move to pinned section
5. Gold border should appear
6. Click "📌 Unpin" to remove
```

### **Test Poll Creation (Organizer)**
```
1. Login as organizer
2. Switch to Polls tab
3. Click "Create Poll"
4. Enter: "What's your favorite music?"
5. Add options: "Afrobeat", "Highlife", "Gospel"
6. Click "Create Poll"
7. Poll should appear in list
```

### **Test Poll Voting**
```
1. Open polls tab
2. Click on any option
3. Vote count should increase
4. Percentage should update
5. Progress bar should animate
6. Try voting again - should be disabled
```

---

## 📝 Backend API (TODO)

### **Chat Endpoints**
```python
# Get messages
GET /api/events/{event_id}/messages
Response: [{ message_id, user_id, message, timestamp, is_pinned }]

# Send message
POST /api/events/{event_id}/messages
Body: { message: "Hello!" }
Response: { message_id, timestamp }

# Pin message (organizer only)
PATCH /api/events/{event_id}/messages/{message_id}/pin
Response: { is_pinned: true, pinned_at }

# Delete message
DELETE /api/events/{event_id}/messages/{message_id}
Response: { success: true }
```

### **Poll Endpoints**
```python
# Get polls
GET /api/events/{event_id}/polls
Response: [{ poll_id, question, options, total_votes, is_active }]

# Create poll (organizer only)
POST /api/events/{event_id}/polls
Body: { question, options: ["Option1", "Option2"] }
Response: { poll_id, created_at }

# Vote on poll
POST /api/events/{event_id}/polls/{poll_id}/vote
Body: { selected_option: 0 }
Response: { success: true, new_total }

# Close poll (organizer only)
PATCH /api/events/{event_id}/polls/{poll_id}/close
Response: { is_active: false, closed_at }
```

### **Access Control**
```python
# Check access
GET /api/events/{event_id}/community/access
Response: { has_access: true, access_type: "ticket_holder" }

# Grant access (when ticket purchased)
POST /api/events/{event_id}/community/access
Body: { user_id, access_type }
Response: { access_id, granted_at }
```

---

## 🎯 Access Rules

| User Type | Chat | Send Messages | Pin Messages | Delete Own | Delete Any | Create Polls | Vote Polls |
|-----------|------|---------------|--------------|------------|------------|--------------|------------|
| **Organizer** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Ticket Holder** | ✅ | ✅ | ❌ | ✅ | ❌ | ❌ | ✅ |
| **Guest (with ticket)** | ✅ | ✅ | ❌ | ✅ | ❌ | ❌ | ✅ |
| **No Ticket** | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

---

## ✨ Features Summary

### **For Attendees:**
- ✅ Chat with other attendees
- ✅ Ask questions to organizer
- ✅ Vote on polls
- ✅ See pinned important messages
- ✅ Delete own messages
- ✅ Real-time updates

### **For Organizers:**
- ✅ All attendee features
- ✅ Pin important announcements
- ✅ Delete inappropriate messages
- ✅ Create polls for engagement
- ✅ Close/reopen polls
- ✅ Organizer badge display
- ✅ Moderate community

### **For Guests:**
- ✅ Same as ticket holders
- ✅ Access with purchased tickets
- ✅ Session-based access

---

## 🚀 Next Steps

### **Immediate**
1. Create backend API routes
2. Integrate WebSocket for real-time updates
3. Add image/file sharing
4. Add emoji reactions

### **Short Term**
1. Member list with online status
2. Direct messaging between users
3. Notification system
4. Search messages
5. Message threading/replies

### **Long Term**
1. Voice/video chat
2. Screen sharing for presentations
3. Breakout rooms
4. AI moderation
5. Analytics dashboard

---

## 📊 Analytics Tracking

### **Metrics to Track**
- Messages sent per event
- Poll participation rate
- Active users in community
- Peak activity times
- Most engaged users
- Pinned message views

### **SQL Queries**

**Community Activity:**
```sql
SELECT 
    e.title,
    COUNT(DISTINCT cm.user_id) as active_users,
    COUNT(cm.message_id) as total_messages,
    COUNT(p.poll_id) as total_polls
FROM events e
LEFT JOIN chat_messages cm ON e.event_id = cm.event_id
LEFT JOIN polls p ON e.event_id = p.event_id
WHERE e.event_id = ?
GROUP BY e.event_id;
```

**Poll Engagement:**
```sql
SELECT 
    p.question,
    p.total_votes,
    COUNT(DISTINCT eca.user_id) as total_attendees,
    (p.total_votes / COUNT(DISTINCT eca.user_id) * 100) as participation_rate
FROM polls p
JOIN event_community_access eca ON p.event_id = eca.event_id
WHERE p.event_id = ?
GROUP BY p.poll_id;
```

---

## ✅ Status

- **Chat Room**: ✅ Complete (frontend)
- **Polls**: ✅ Complete (frontend)
- **Pin Messages**: ✅ Complete (frontend)
- **Access Control**: ✅ Complete (database)
- **Backend API**: ⏳ To implement
- **Real-time Updates**: ⏳ To implement (WebSocket)
- **Documentation**: ✅ Complete

---

**Event community system is ready for backend integration!** 💬🎉

