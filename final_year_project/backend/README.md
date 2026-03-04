# Prestige Events - FastAPI Backend

Event Management System API built with FastAPI and MySQL for Ghana.

## 🚀 Features

- **Authentication**: JWT-based authentication with role-based access control (Admin, Organizer, Attendee)
- **Event Management**: Full CRUD operations with approval workflow
- **Ticket System**: Multiple ticket types (Regular, VIP, Group)
- **Payment Integration**: Ready for MoMo (MTN Mobile Money) integration
- **Social Features**: Event chat, polls, and community engagement
- **Gamification**: Badge system and points
- **Cultural Support**: Multi-language tags (English, Twi, Ga, Ewe)
- **Analytics**: Event metrics and attendance tracking

## 📋 Prerequisites

- Python 3.9+
- MySQL 8.0+
- pip (Python package manager)

## 🛠️ Installation

### 1. Clone and Navigate

```bash
cd "c:\Users\ahors\Documents\Code base\final_year_project\backend"
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

**Create MySQL Database:**

```sql
CREATE DATABASE prestige_events CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

**Run Schema:**

```bash
mysql -u root -p prestige_events < ../schema.sql
```

### 5. Environment Configuration

Copy `.env.example` to `.env` and update values:

```bash
cp .env.example .env
```

Edit `.env` with your settings:

```env
DATABASE_URL=mysql+aiomysql://root:your_password@localhost:3306/prestige_events
DB_PASSWORD=your_mysql_password
SECRET_KEY=generate-a-secure-random-key-here
```

**Generate SECRET_KEY:**

```python
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

## 🏃 Running the Application

### Development Mode

```bash
python main.py
```

Or with uvicorn directly:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 📚 API Documentation

Once running, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔑 API Endpoints

### Authentication

- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login (OAuth2 form)
- `POST /api/auth/login/json` - Login (JSON body)

### Events

- `GET /api/events/` - List events (with filters)
- `POST /api/events/` - Create event (Organizer+)
- `GET /api/events/{id}` - Get event details
- `PUT /api/events/{id}` - Update event (Owner/Admin)
- `DELETE /api/events/{id}` - Delete event (Owner/Admin)
- `PATCH /api/events/{id}/approve` - Approve event (Admin)
- `GET /api/events/organizer/my-events` - Get my events

## 🧪 Testing

### Test Registration

```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "Test1234",
    "role": "attendee",
    "full_name": "Test User",
    "location": "Accra"
  }'
```

### Test Login

```bash
curl -X POST "http://localhost:8000/api/auth/login/json" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "Test1234"
  }'
```

## 📁 Project Structure

```
backend/
├── config/
│   ├── database.py      # Database connection
│   └── settings.py      # App settings
├── models/              # SQLAlchemy models
│   ├── user.py
│   ├── event.py
│   ├── ticket.py
│   └── ...
├── schemas/             # Pydantic schemas
│   ├── user.py
│   └── event.py
├── routes/              # API endpoints
│   ├── auth.py
│   └── events.py
├── utils/               # Helper functions
│   ├── security.py      # JWT & password hashing
│   └── dependencies.py  # Auth dependencies
├── main.py              # FastAPI app
├── requirements.txt     # Dependencies
└── .env                 # Environment variables
```

## 🔐 Authentication Flow

1. **Register**: `POST /api/auth/register`
2. **Login**: `POST /api/auth/login/json`
3. **Receive JWT Token**: Use in `Authorization: Bearer <token>` header
4. **Access Protected Routes**: Include token in all requests

## 🎯 Next Steps

### Immediate Tasks

1. **Create seed data** for testing
2. **Implement remaining routes**:
   - Tickets CRUD
   - Registrations
   - Payments (MoMo integration)
   - Chat (WebSocket)
   - Polls
3. **Connect frontend** to API
4. **Add input validation**
5. **Implement rate limiting**

### Future Enhancements

- WebSocket support for real-time chat
- Email notifications
- File upload for event images
- Advanced analytics dashboard
- AI-powered recommendations
- SMS notifications via Ghana APIs

## 🐛 Troubleshooting

### Database Connection Error

```bash
# Check MySQL is running
mysql -u root -p

# Verify database exists
SHOW DATABASES;
```

### Import Errors

```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### CORS Issues

Update `ALLOWED_ORIGINS` in `.env`:

```env
ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:5500
```

## 📞 Support

For issues or questions, check the API documentation at `/docs` or review the code comments.

## 📄 License

This project is for educational purposes (Final Year Project).
