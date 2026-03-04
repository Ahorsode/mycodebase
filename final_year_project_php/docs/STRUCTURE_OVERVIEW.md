# 📂 Project Structure Overview

## ✅ Reorganized Structure (Your Preferred Layout)

```
final_year_project/
│
├── frontend/                          # All frontend code
│   ├── public/                        # Public attendee view
│   │   ├── index.html                 # Main landing page (was index2.html)
│   │   ├── styles.css                 # Styles (was index2.css)
│   │   └── script.js                  # JavaScript (was index2.js)
│   │
│   ├── organizer/                     # Organizer dashboard
│   │   ├── index.html                 # Dashboard page
│   │   ├── styles.css                 # Organizer styles
│   │   └── script.js                  # Organizer logic
│   │
│   └── admin/                         # Admin dashboard
│       ├── index3.html                # Admin page
│       ├── styles3.css                # Admin styles
│       └── script3.js                 # Admin logic
│
├── backend/                           # FastAPI backend
│   ├── config/                        # Configuration
│   │   ├── __init__.py
│   │   ├── database.py                # Database connection
│   │   └── settings.py                # App settings
│   │
│   ├── controllers/                   # Business logic layer
│   │   ├── __init__.py
│   │   ├── auth_controller.py         # Auth business logic
│   │   └── event_controller.py        # Event business logic
│   │
│   ├── models/                        # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── user.py                    # User model
│   │   ├── event.py                   # Event model
│   │   ├── category.py                # Category model
│   │   ├── ticket.py                  # Ticket model
│   │   ├── registration.py            # Registration model
│   │   ├── payment.py                 # Payment model
│   │   ├── chat.py                    # Chat message model
│   │   ├── poll.py                    # Poll models
│   │   ├── badge.py                   # Badge models
│   │   ├── preference.py              # User preference model
│   │   ├── analytics.py               # Analytics model
│   │   └── promotion.py               # Promotion model
│   │
│   ├── routes/                        # API endpoints
│   │   ├── __init__.py
│   │   ├── auth.py                    # Authentication routes
│   │   └── events.py                  # Event routes
│   │
│   ├── middleware/                    # Middleware layer
│   │   ├── __init__.py
│   │   ├── auth_middleware.py         # Auth middleware
│   │   └── validation_middleware.py   # Validation middleware
│   │
│   ├── utils/                         # Helper functions
│   │   ├── __init__.py
│   │   ├── security.py                # JWT & password hashing
│   │   └── dependencies.py            # FastAPI dependencies
│   │
│   ├── schemas/                       # Pydantic schemas
│   │   ├── __init__.py
│   │   ├── user.py                    # User schemas
│   │   └── event.py                   # Event schemas
│   │
│   ├── main.py                        # FastAPI app entry point
│   ├── requirements.txt               # Python dependencies
│   ├── .env.example                   # Environment template
│   ├── .gitignore                     # Git ignore rules
│   └── README.md                      # Backend documentation
│
├── database/                          # Database files
│   ├── schema.sql                     # Database schema (14 tables)
│   └── seeds.sql                      # Sample data for testing
│
├── docs/                              # Documentation
│   ├── API_DOCS.md                    # Complete API reference
│   ├── SETUP_GUIDE.md                 # Setup instructions
│   ├── PROJECT_SUMMARY.md             # Project overview
│   └── STRUCTURE_OVERVIEW.md          # This file
│
└── README.md                          # Main project README
```

## 📊 File Count Summary

### Frontend
- **Public**: 3 files (HTML, CSS, JS)
- **Organizer**: 3 files (HTML, CSS, JS)
- **Admin**: 3 files (HTML, CSS, JS)
- **Total**: 9 files

### Backend
- **Config**: 3 files
- **Controllers**: 3 files (2 controllers + __init__)
- **Models**: 14 files (12 models + __init__ + base)
- **Routes**: 3 files (2 routes + __init__)
- **Middleware**: 3 files (2 middleware + __init__)
- **Utils**: 3 files (2 utils + __init__)
- **Schemas**: 3 files (2 schemas + __init__)
- **Root**: 4 files (main.py, requirements.txt, .env.example, README.md)
- **Total**: 36 files

### Database
- **schema.sql**: Database structure
- **seeds.sql**: Sample data
- **Total**: 2 files

### Documentation
- **API_DOCS.md**: API reference
- **SETUP_GUIDE.md**: Setup guide
- **PROJECT_SUMMARY.md**: Project summary
- **STRUCTURE_OVERVIEW.md**: This file
- **Total**: 4 files

### Root
- **README.md**: Main documentation
- **Total**: 1 file

**Grand Total**: ~52 files

## 🎯 Key Changes Made

### 1. Frontend Reorganization
- ✅ Moved `index2.html` → `frontend/public/index.html`
- ✅ Moved `index2.css` → `frontend/public/styles.css`
- ✅ Moved `index2.js` → `frontend/public/script.js`
- ✅ Copied `Organizer/*` → `frontend/organizer/`
- ✅ Copied `admin/*` → `frontend/admin/`

### 2. Backend Structure
- ✅ Added `controllers/` layer for business logic
- ✅ Added `middleware/` for auth & validation
- ✅ Kept existing `models/`, `routes/`, `utils/`, `schemas/`
- ✅ Updated routes to use controllers

### 3. Database Organization
- ✅ Moved `schema.sql` → `database/schema.sql`
- ✅ Created `seeds.sql` with sample data

### 4. Documentation
- ✅ Moved docs to `docs/` folder
- ✅ Created comprehensive API documentation
- ✅ Created structure overview (this file)

## 🏗️ Architecture Layers

### 1. Presentation Layer (Frontend)
- **Public**: Event discovery, browsing, registration
- **Organizer**: Event creation, management, analytics
- **Admin**: Approval workflow, user management, system admin

### 2. API Layer (Routes)
- **Routes**: HTTP endpoint definitions
- **Middleware**: Request/response processing
- **Dependencies**: Auth, validation, DB sessions

### 3. Business Logic Layer (Controllers)
- **Controllers**: Business rules and workflows
- **Validation**: Data validation and sanitization
- **Authorization**: Permission checks

### 4. Data Access Layer (Models)
- **Models**: SQLAlchemy ORM models
- **Schemas**: Pydantic validation schemas
- **Database**: MySQL connection and sessions

### 5. Data Layer (Database)
- **Schema**: Table definitions and relationships
- **Seeds**: Sample data for development
- **Migrations**: (Future) Database version control

## 🔄 Request Flow

```
Frontend Request
    ↓
API Route (routes/)
    ↓
Middleware (middleware/)
    ↓
Controller (controllers/)
    ↓
Model (models/)
    ↓
Database (MySQL)
    ↓
Response back through layers
```

## 📝 Naming Conventions

### Files
- **Python**: `snake_case.py`
- **HTML**: `lowercase.html` or `name.html`
- **CSS**: `lowercase.css` or `name.css`
- **JavaScript**: `lowercase.js` or `name.js`

### Code
- **Classes**: `PascalCase`
- **Functions**: `snake_case`
- **Variables**: `snake_case`
- **Constants**: `UPPER_SNAKE_CASE`

### Database
- **Tables**: `snake_case` (plural)
- **Columns**: `snake_case`
- **Foreign Keys**: `table_id`

## 🎨 Design Patterns Used

1. **MVC Pattern** (Modified)
   - Models: Data layer
   - Views: Frontend
   - Controllers: Business logic

2. **Repository Pattern**
   - Controllers abstract database operations
   - Models define data structure

3. **Dependency Injection**
   - FastAPI's Depends() for DB sessions
   - Middleware for auth

4. **Factory Pattern**
   - Database session factory
   - Token creation

## 🚀 Benefits of This Structure

### ✅ Separation of Concerns
- Frontend, backend, database, docs clearly separated
- Each layer has specific responsibility

### ✅ Scalability
- Easy to add new features
- Controllers can be extended
- Routes can be added independently

### ✅ Maintainability
- Clear file organization
- Easy to locate code
- Logical grouping

### ✅ Testability
- Controllers can be unit tested
- Routes can be integration tested
- Models can be tested independently

### ✅ Collaboration
- Frontend and backend can be developed in parallel
- Clear API contract (API_DOCS.md)
- Multiple developers can work simultaneously

## 📚 Next Steps

1. **Frontend Integration**
   - Update `frontend/public/script.js` to call backend API
   - Add authentication flow
   - Implement token storage

2. **Additional Routes**
   - Tickets CRUD
   - Registrations
   - Payments
   - Chat (WebSocket)
   - Polls

3. **Testing**
   - Unit tests for controllers
   - Integration tests for routes
   - End-to-end tests

4. **Deployment**
   - Docker containerization
   - CI/CD pipeline
   - Production configuration

---

**Structure Version**: 2.0 (Reorganized)
**Last Updated**: October 4, 2025
