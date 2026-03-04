# 🎉 Prestige Events - Event Management System

A comprehensive event management platform for Ghana, built with FastAPI (Python) and MySQL.

## 📁 Project Structure

```
final_year_project/
├── frontend/
│   ├── public/          # Public attendee view (index.html, styles.css, script.js)
│   ├── organizer/       # Organizer dashboard
│   └── admin/           # Admin dashboard
├── backend/
│   ├── config/          # Database & settings configuration
│   ├── controllers/     # Business logic layer
│   ├── models/          # SQLAlchemy ORM models (14 tables)
│   ├── routes/          # API endpoints
│   ├── middleware/      # Authentication & validation
│   ├── utils/           # Helper functions
│   ├── schemas/         # Pydantic validation schemas
│   ├── main.py          # FastAPI application entry point
│   └── requirements.txt # Python dependencies
├── database/
│   ├── schema.sql       # Database schema (14 tables)
│   └── seeds.sql        # Sample data for testing
└── docs/
    ├── API_DOCS.md      # Complete API documentation
    ├── SETUP_GUIDE.md   # Step-by-step setup instructions
    └── PROJECT_SUMMARY.md # Project overview
```

## ✨ Features

### Core Features
- 🔐 **JWT Authentication** with role-based access control
- 🎫 **Event Management** with approval workflow
- 💳 **Ticket System** (Regular, VIP, Group)
- 💰 **Payment Integration** (MoMo ready)
- 📊 **Analytics & Reporting**
- 💬 **Event Chat** (real-time messaging)
- 📊 **Polls & Surveys**
- 🏆 **Gamification** (badges, points)

### Ghana-Specific Features
- 🌍 **Multi-language support** (English, Twi, Ga, Ewe)
- 🎵 **Cultural tags** (Afrobeat, Highlife, etc.)
- 📍 **Local locations** (Accra, Kumasi, Takoradi)
- 💸 **MTN MoMo integration** ready

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- MySQL 8.0+
- pip

### 1. Database Setup

```bash
# Create database
mysql -u root -p
CREATE DATABASE prestige_events;
exit

# Run schema
cd database
mysql -u root -p prestige_events < schema.sql

# Load sample data (optional)
mysql -u root -p prestige_events < seeds.sql
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
copy .env.example .env
# Edit .env with your settings
```

### 3. Start Server

```bash
python main.py
```

Server runs at: **http://localhost:8000**

### 4. Test API

Visit: **http://localhost:8000/docs** for interactive API documentation

## 📚 Documentation

- **[API Documentation](docs/API_DOCS.md)** - Complete API reference
- **[Setup Guide](docs/SETUP_GUIDE.md)** - Detailed setup instructions
- **[Project Summary](docs/PROJECT_SUMMARY.md)** - Project overview

## 🔑 Default Test Accounts

After running `seeds.sql`:

| Role | Email | Password |
|------|-------|----------|
| Admin | admin@prestige.com | Password123 |
| Organizer | organizer@prestige.com | Password123 |
| Attendee | kofi@example.com | Password123 |

## 🎯 API Endpoints

### Authentication
- `POST /api/auth/register` - Register user
- `POST /api/auth/login/json` - Login

### Events
- `GET /api/events/` - List events (with filters)
- `POST /api/events/` - Create event
- `GET /api/events/{id}` - Get event details
- `PUT /api/events/{id}` - Update event
- `DELETE /api/events/{id}` - Delete event
- `PATCH /api/events/{id}/approve` - Approve event (Admin)

See [API_DOCS.md](docs/API_DOCS.md) for complete reference.

## 🛠️ Technology Stack

### Backend
- **FastAPI** 0.104.1 - Modern Python web framework
- **SQLAlchemy** 2.0 - ORM with async support
- **MySQL** 8.0+ - Database
- **JWT** - Authentication
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling (Grid, Flexbox)
- **Vanilla JavaScript** - ES6+

## 📊 Database Schema

14 interconnected tables:
- Users (authentication & profiles)
- Events (event management)
- Categories (event categorization)
- Tickets (ticket types & pricing)
- Registrations (attendee bookings)
- Payments (transaction records)
- Chat Messages (event discussions)
- Polls & Poll Responses (engagement)
- Badges & User Badges (gamification)
- User Preferences (AI matching)
- Analytics Logs (metrics)
- Promotions (marketing)

## 🔐 Security

- Password hashing (bcrypt)
- JWT token authentication
- Role-based access control
- SQL injection prevention (ORM)
- CORS configuration
- Environment variables for secrets

## 🧪 Testing

```bash
# Register user
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@example.com","password":"Test1234","role":"attendee"}'

# Login
curl -X POST "http://localhost:8000/api/auth/login/json" \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"Test1234"}'

# Get events
curl "http://localhost:8000/api/events/"
```

## 📈 Development Roadmap

### Phase 1: Core Features ✅
- [x] Authentication system
- [x] Event CRUD operations
- [x] Database schema
- [x] API documentation

### Phase 2: Integration (In Progress)
- [ ] Frontend-backend connection
- [ ] Ticket booking flow
- [ ] Payment integration (MoMo)
- [ ] User dashboard

### Phase 3: Advanced Features
- [ ] Real-time chat (WebSocket)
- [ ] Email notifications
- [ ] SMS alerts
- [ ] Analytics dashboard
- [ ] AI recommendations

### Phase 4: Production
- [ ] Testing & QA
- [ ] Performance optimization
- [ ] Deployment
- [ ] Mobile app

## 🤝 Contributing

This is a final year project. For issues or suggestions:
1. Check existing documentation
2. Review API docs
3. Test with sample data

## 📄 License

Educational project - Final Year Project

## 👥 Team

- **Developer**: [Your Name]
- **Institution**: [Your University]
- **Year**: 2025

## 📞 Support

- **API Docs**: http://localhost:8000/docs
- **Documentation**: See `/docs` folder
- **Issues**: Check logs and error messages

## 🎓 Academic Context

This project demonstrates:
- Full-stack web development
- RESTful API design
- Database design & normalization
- Authentication & authorization
- Modern Python frameworks
- Software architecture patterns

---

**Status**: 🟢 Active Development
**Version**: 1.0.0
**Last Updated**: October 4, 2025
