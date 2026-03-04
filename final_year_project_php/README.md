# 🎉 Prestige Events - Event Management System

A comprehensive event management platform for Ghana, built with PHP and MySQL.

## 📁 Project Structure

```
final_year_project/
├── frontend/
│   ├── public/          # Public attendee view (index.html, styles.css, script.js)
│   ├── organizer/       # Organizer dashboard
│   └── admin/           # Admin dashboard
├── backend/
│   ├── public/          # Web root
│   │   ├── index.php    # Application entry point
│   │   └── .htaccess    # URL rewriting rules
│   ├── src/
│   │   ├── Config/      # Database & settings configuration
│   │   ├── Controllers/ # Business logic layer
│   │   ├── Models/      # Database models
│   │   ├── Utils/       # Helper functions (JWT, Security)
│   │   └── Router.php   # Routing system
│   ├── composer.json    # PHP dependencies
│   └── .env             # Environment configuration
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

## 🚀 Quick Start with XAMPP

### Prerequisites
- **XAMPP** (includes PHP 8.1+ and MySQL 8.0+)
- **Composer** (for PHP dependencies)

### Setup Steps

1. **Start XAMPP MySQL**
   - Open XAMPP Control Panel
   - Click "Start" next to MySQL

2. **Create Database**
   - Open phpMyAdmin: http://localhost/phpmyadmin
   - Create database: `prestige_events`
   - Import: `database\schema.sql`
   - Import: `database\seeds.sql` (optional sample data)

3. **Configure Backend**
   - Edit `backend\.env`:
     ```env
     DB_HOST=localhost
     DB_PORT=3306
     DB_NAME=prestige_events
     DB_USER=root
     DB_PASSWORD=
     ```
     *(Leave password empty for XAMPP default)*

4. **Start the System**
   ```bash
   START_WITH_XAMPP.bat
   ```

5. **Open Frontend**
   - Use VS Code Live Server
   - Right-click `frontend\public\index.html`
   - Select "Open with Live Server"

### Verify It's Working
- Backend Health: http://localhost:8000/health
- API Events: http://localhost:8000/api/events

### Test Your System
```bash
# Run complete system test
test_system.bat

# Test API endpoints
php test_api.php

# Open frontend test in browser
test_frontend.html
```

## 📚 Documentation

- **[XAMPP Setup Guide](XAMPP_SETUP_GUIDE.md)** - Detailed XAMPP instructions
- **[Testing Guide](TESTING_GUIDE.md)** - How to test your system
- **[API Documentation](docs/API_DOCS.md)** - Complete API reference
- **[Setup Guide](docs/SETUP_GUIDE.md)** - General setup instructions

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
- **PHP** 8.1+ - Server-side language
- **PDO** - Database abstraction layer
- **MySQL** 8.0+ - Database
- **JWT** (Firebase PHP-JWT) - Authentication
- **Composer** - Dependency management
- **PSR-4** - Autoloading standard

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

- Password hashing (bcrypt via PHP's password_hash)
- JWT token authentication
- Role-based access control
- SQL injection prevention (PDO prepared statements)
- CORS configuration
- Environment variables for secrets

## 🧪 Testing

```bash
# Register user
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@example.com","password":"Test1234","role":"attendee"}'

# Login
curl -X POST "http://localhost:8000/api/auth/login" \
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

- **API Health**: http://localhost:8000/health
- **Quick Start**: See `GETTING_STARTED.md` for 5-minute setup
- **Documentation**: See documentation links above
- **Issues**: Check logs and error messages

## 🎓 Academic Context

This project demonstrates:
- Full-stack web development
- RESTful API design
- Database design & normalization
- Authentication & authorization
- Modern PHP development practices
- Software architecture patterns
- Backend migration (Python to PHP)

---

**Status**: 🟢 Active Development
**Version**: 1.0.0
**Last Updated**: October 4, 2025
