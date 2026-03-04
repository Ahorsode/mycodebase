## 📚 Prestige Events - API Documentation

**Base URL**: `http://localhost:8000`

**Version**: 1.0.0

---

## 🔐 Authentication

All protected endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <your_jwt_token>
```

### Register User

**POST** `/api/auth/register`

Create a new user account.

**Request Body:**
```json
{
  "username": "string (3-50 chars)",
  "email": "string (valid email)",
  "password": "string (min 8 chars, 1 digit, 1 uppercase)",
  "role": "attendee | organizer | admin",
  "full_name": "string (optional)",
  "phone": "string (optional)",
  "location": "string (optional)",
  "profile_pic_url": "string (optional)"
}
```

**Response:** `201 Created`
```json
{
  "user_id": 1,
  "username": "testuser",
  "email": "test@example.com",
  "role": "attendee",
  "full_name": "Test User",
  "phone": "+233244123456",
  "location": "Accra",
  "points": 0,
  "created_at": "2025-10-04T12:00:00",
  "updated_at": "2025-10-04T12:00:00"
}
```

**Errors:**
- `400` - Username or email already exists
- `422` - Validation error

---

### Login (JSON)

**POST** `/api/auth/login/json`

Login with email and password.

**Request Body:**
```json
{
  "email": "test@example.com",
  "password": "Password123"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Errors:**
- `401` - Invalid credentials

---

### Login (OAuth2 Form)

**POST** `/api/auth/login`

Login using OAuth2 password flow (for Swagger UI).

**Form Data:**
- `username`: email address
- `password`: password

**Response:** Same as JSON login

---

## 🎉 Events

### List Events

**GET** `/api/events/`

Get paginated list of events with optional filters.

**Query Parameters:**
- `page` (int, default: 1) - Page number
- `page_size` (int, default: 10, max: 100) - Items per page
- `status` (string, optional) - Filter by approval status: `pending`, `approved`, `rejected`
- `location` (string, optional) - Filter by location (partial match)
- `category_id` (int, optional) - Filter by category ID
- `search` (string, optional) - Search in title, description, venue
- `date_from` (date, optional) - Filter events from this date (YYYY-MM-DD)
- `date_to` (date, optional) - Filter events until this date (YYYY-MM-DD)

**Response:** `200 OK`
```json
{
  "total": 50,
  "page": 1,
  "page_size": 10,
  "events": [
    {
      "event_id": 1,
      "organizer_id": 2,
      "title": "Afrobeat Night 2025",
      "description": "Experience the best of Afrobeat music...",
      "date": "2025-12-15",
      "time": "20:00:00",
      "venue": "Accra International Conference Centre",
      "location": "Accra",
      "capacity": 500,
      "is_hybrid": false,
      "approval_status": "approved",
      "cultural_tags": ["Afrobeat", "Highlife", "Dance"],
      "category_id": 1,
      "created_at": "2025-10-04T12:00:00",
      "updated_at": "2025-10-04T12:00:00"
    }
  ]
}
```

**Example Requests:**
```bash
# Get all approved events
GET /api/events/

# Search for tech events in Accra
GET /api/events/?search=tech&location=Accra

# Get events in December 2025
GET /api/events/?date_from=2025-12-01&date_to=2025-12-31

# Get pending events (requires admin)
GET /api/events/?status=pending
```

---

### Get Event Details

**GET** `/api/events/{event_id}`

Get details of a specific event.

**Path Parameters:**
- `event_id` (int) - Event ID

**Response:** `200 OK`
```json
{
  "event_id": 1,
  "organizer_id": 2,
  "title": "Afrobeat Night 2025",
  "description": "Experience the best of Afrobeat music...",
  "date": "2025-12-15",
  "time": "20:00:00",
  "venue": "Accra International Conference Centre",
  "location": "Accra",
  "capacity": 500,
  "is_hybrid": false,
  "approval_status": "approved",
  "cultural_tags": ["Afrobeat", "Highlife", "Dance"],
  "category_id": 1,
  "created_at": "2025-10-04T12:00:00",
  "updated_at": "2025-10-04T12:00:00"
}
```

**Errors:**
- `404` - Event not found

---

### Create Event

**POST** `/api/events/`

Create a new event (Organizer/Admin only).

**Authentication:** Required (Organizer or Admin role)

**Request Body:**
```json
{
  "title": "string (5-255 chars)",
  "description": "string (min 20 chars)",
  "date": "2025-12-15",
  "time": "20:00:00",
  "venue": "string",
  "location": "string (optional)",
  "capacity": 500,
  "is_hybrid": false,
  "cultural_tags": ["tag1", "tag2"],
  "category_id": 1
}
```

**Response:** `201 Created`
```json
{
  "event_id": 8,
  "organizer_id": 2,
  "title": "New Event",
  "approval_status": "pending",
  ...
}
```

**Errors:**
- `401` - Not authenticated
- `403` - Not authorized (not organizer/admin)
- `422` - Validation error

---

### Update Event

**PUT** `/api/events/{event_id}`

Update an existing event (Owner or Admin only).

**Authentication:** Required (Event owner or Admin)

**Path Parameters:**
- `event_id` (int) - Event ID

**Request Body:** (all fields optional)
```json
{
  "title": "string",
  "description": "string",
  "date": "2025-12-20",
  "time": "19:00:00",
  "venue": "string",
  "location": "string",
  "capacity": 600,
  "is_hybrid": true,
  "cultural_tags": ["tag1", "tag2"],
  "category_id": 2
}
```

**Response:** `200 OK` - Updated event object

**Errors:**
- `401` - Not authenticated
- `403` - Not authorized
- `404` - Event not found

---

### Delete Event

**DELETE** `/api/events/{event_id}`

Delete an event (Owner or Admin only).

**Authentication:** Required (Event owner or Admin)

**Path Parameters:**
- `event_id` (int) - Event ID

**Response:** `204 No Content`

**Errors:**
- `401` - Not authenticated
- `403` - Not authorized
- `404` - Event not found

---

### Approve/Reject Event

**PATCH** `/api/events/{event_id}/approve`

Approve or reject an event (Admin only).

**Authentication:** Required (Admin role)

**Path Parameters:**
- `event_id` (int) - Event ID

**Request Body:**
```json
{
  "approval_status": "approved | rejected"
}
```

**Response:** `200 OK` - Updated event object

**Errors:**
- `401` - Not authenticated
- `403` - Not authorized (not admin)
- `404` - Event not found

---

### Get My Events

**GET** `/api/events/organizer/my-events`

Get all events created by the current organizer.

**Authentication:** Required (Organizer or Admin role)

**Response:** `200 OK`
```json
[
  {
    "event_id": 1,
    "title": "My Event 1",
    ...
  },
  {
    "event_id": 2,
    "title": "My Event 2",
    ...
  }
]
```

**Errors:**
- `401` - Not authenticated
- `403` - Not authorized (not organizer/admin)

---

## 📊 Response Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 204 | No Content - Request successful, no content to return |
| 400 | Bad Request - Invalid request data |
| 401 | Unauthorized - Authentication required |
| 403 | Forbidden - Insufficient permissions |
| 404 | Not Found - Resource not found |
| 422 | Unprocessable Entity - Validation error |
| 500 | Internal Server Error - Server error |

---

## 🔒 Role-Based Access Control

### Roles

1. **Attendee** (default)
   - View approved events
   - Register for events
   - View own registrations

2. **Organizer**
   - All attendee permissions
   - Create events
   - Update/delete own events
   - View own event analytics

3. **Admin**
   - All permissions
   - Approve/reject events
   - Manage all events
   - View all analytics
   - Manage users

---

## 🧪 Testing Examples

### Using cURL

**Register:**
```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "Test1234",
    "role": "attendee",
    "location": "Accra"
  }'
```

**Login:**
```bash
curl -X POST "http://localhost:8000/api/auth/login/json" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "Test1234"
  }'
```

**Create Event:**
```bash
curl -X POST "http://localhost:8000/api/events/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{
    "title": "Test Event",
    "description": "This is a test event description that is long enough",
    "date": "2025-12-20",
    "time": "19:00:00",
    "venue": "Test Venue",
    "location": "Accra",
    "capacity": 100,
    "category_id": 1
  }'
```

### Using JavaScript (Frontend)

```javascript
// Login
const login = async (email, password) => {
  const response = await fetch('http://localhost:8000/api/auth/login/json', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password })
  });
  const data = await response.json();
  localStorage.setItem('token', data.access_token);
  return data;
};

// Fetch events
const fetchEvents = async () => {
  const response = await fetch('http://localhost:8000/api/events/');
  const data = await response.json();
  return data.events;
};

// Create event (authenticated)
const createEvent = async (eventData) => {
  const token = localStorage.getItem('token');
  const response = await fetch('http://localhost:8000/api/events/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify(eventData)
  });
  return await response.json();
};
```

---

## 📖 Interactive Documentation

Visit these URLs when the server is running:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

Both provide interactive API testing interfaces.

---

## 🚀 Rate Limiting

Currently no rate limiting is implemented. In production, consider adding:
- 100 requests per minute for authenticated users
- 20 requests per minute for unauthenticated users

---

## 🔄 Pagination

All list endpoints support pagination:

- Default page size: 10
- Maximum page size: 100
- Page numbers start at 1

Response includes:
- `total`: Total number of items
- `page`: Current page number
- `page_size`: Items per page
- `items`: Array of items

---

## 📝 Notes

1. **Dates**: Use ISO 8601 format (YYYY-MM-DD)
2. **Times**: Use 24-hour format (HH:MM:SS)
3. **Tokens**: JWT tokens expire after 30 minutes (configurable)
4. **CORS**: Configured for localhost development
5. **Validation**: All inputs are validated using Pydantic schemas

---

**Last Updated**: October 4, 2025
**API Version**: 1.0.0
