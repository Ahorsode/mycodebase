# 📱 Client-Server Application

A simple client-server application built with Python Flask backend and MariaDB database, designed to run on your laptop as a server and be accessed from your phone as a client.

## 🏗️ Architecture

- **Backend**: Python Flask server with RESTful API
- **Database**: MariaDB for data persistence
- **Frontend**: Mobile-friendly HTML/JavaScript client
- **Communication**: HTTP REST API with CORS support

## 🚀 Features

- **User Management**: Create and view users
- **Messaging System**: Send and view messages between users
- **Real-time Updates**: Refresh data with simple button clicks
- **Mobile Responsive**: Optimized for mobile devices
- **Health Monitoring**: Server and database status checks

## 📋 Prerequisites

- Python 3.7+
- MariaDB/MySQL server
- Network access between laptop and phone

## 🛠️ Installation & Setup

### 1. Clone/Download the Project

```bash
# If using git
git clone <repository-url>
cd server-405

# Or simply download and extract the files
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up MariaDB

#### Option A: Using the SQL Script
1. Open your MariaDB client (e.g., HeidiSQL, phpMyAdmin, or command line)
2. Run the `database_setup.sql` script
3. Create a user with appropriate permissions

#### Option B: Manual Setup
```sql
CREATE DATABASE client_server_db;
USE client_server_db;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

### 4. Configure Environment Variables

1. Copy `env_example.txt` to `.env`
2. Update the database credentials:

```bash
# Create .env file
cp env_example.txt .env

# Edit .env with your database settings
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_actual_password
DB_NAME=client_server_db
DB_PORT=3306
```

### 5. Find Your Laptop's IP Address

**On Windows:**
```bash
ipconfig
```
Look for "IPv4 Address" under your active network adapter.

**On macOS/Linux:**
```bash
ifconfig
# or
ip addr show
```

### 6. Update Client Configuration

Edit `templates/index.html` and update the `SERVER_URL` variable:

```javascript
const SERVER_URL = 'http://YOUR_LAPTOP_IP:5000';
```

Replace `YOUR_LAPTOP_IP` with your actual laptop's IP address.

## 🚀 Running the Application

### 1. Start the Server

```bash
python app.py
```

The server will start on `http://0.0.0.0:5000`

### 2. Access from Your Phone

1. Make sure your phone is connected to the same WiFi network as your laptop
2. Open your phone's web browser
3. Navigate to: `http://YOUR_LAPTOP_IP:5000`

## 🔧 Configuration Options

### Database Connection
- Modify database settings in `.env` file
- Update connection parameters in `app.py` if needed

### Server Settings
- Change port in `app.py` (default: 5000)
- Modify host binding (default: 0.0.0.0 for external access)

### Client Settings
- Update `SERVER_URL` in `templates/index.html`
- Customize UI colors and styling in the CSS section

## 📱 Using the Application

### User Management
1. **Create User**: Enter username and email, click "Create User"
2. **View Users**: Click "Refresh Users" to see all registered users

### Messaging
1. **Send Message**: Enter a user ID and message, click "Send Message"
2. **View Messages**: Click "Refresh Messages" to see all messages

### Health Check
- Click "Check Health" to verify server and database connectivity

## 🐛 Troubleshooting

### Common Issues

**1. Connection Refused**
- Ensure the server is running (`python app.py`)
- Check if port 5000 is not blocked by firewall
- Verify the IP address is correct

**2. Database Connection Failed**
- Check MariaDB service is running
- Verify database credentials in `.env`
- Ensure database and tables exist

**3. CORS Errors**
- The server includes CORS headers, but some browsers may still block requests
- Try using a different browser or disable strict security settings

**4. Phone Can't Connect**
- Verify both devices are on the same WiFi network
- Check Windows Firewall settings
- Try temporarily disabling antivirus/firewall

### Debug Mode

The server runs in debug mode by default. Check the console output for detailed error messages.

## 🔒 Security Notes

- This is a development setup - not recommended for production
- Database credentials are stored in plain text
- Server accepts connections from any IP address
- No authentication or authorization implemented

## 📚 API Endpoints

- `GET /` - Main HTML page
- `GET /api/users` - List all users
- `POST /api/users` - Create new user
- `GET /api/messages` - List all messages
- `POST /api/messages` - Create new message
- `GET /api/health` - Server health check

## 🎯 Next Steps

Potential enhancements for this project:
- User authentication and sessions
- Real-time messaging with WebSockets
- File upload capabilities
- User profiles and avatars
- Message encryption
- Push notifications

## 📞 Support

If you encounter issues:
1. Check the console output for error messages
2. Verify all prerequisites are installed
3. Ensure network connectivity between devices
4. Check database connection and permissions

---

**Happy coding! 🎉**
