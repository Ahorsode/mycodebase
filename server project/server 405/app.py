from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv
import json
from datetime import datetime

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', '18442223'),
    'database': os.getenv('DB_NAME', 'client_server_db'),
    'port': int(os.getenv('DB_PORT', 3306))
}

def get_db_connection():
    """Create and return database connection"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MariaDB: {e}")
        return None

def init_database():
    """Initialize database and create tables"""
    connection = get_db_connection()
    if connection:
        try:
            cursor = connection.cursor()
            
            # Create users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create messages table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT,
                    message TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            """)
            
            connection.commit()
            print("Database initialized successfully!")
            
        except Error as e:
            print(f"Error initializing database: {e}")
        finally:
            connection.close()

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/api/users', methods=['GET'])
def get_users():
    """Get all users"""
    connection = get_db_connection()
    if connection:
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT id, username, email, created_at FROM users")
            users = cursor.fetchall()
            
            # Convert datetime objects to strings for JSON serialization
            for user in users:
                if user['created_at']:
                    user['created_at'] = user['created_at'].isoformat()
            
            return jsonify({'users': users, 'status': 'success'})
        except Error as e:
            return jsonify({'error': str(e), 'status': 'error'}), 500
        finally:
            connection.close()
    return jsonify({'error': 'Database connection failed', 'status': 'error'}), 500

@app.route('/api/users', methods=['POST'])
def create_user():
    """Create a new user"""
    data = request.get_json()
    
    if not data or 'username' not in data or 'email' not in data:
        return jsonify({'error': 'Username and email are required', 'status': 'error'}), 400
    
    connection = get_db_connection()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO users (username, email) VALUES (%s, %s)",
                (data['username'], data['email'])
            )
            connection.commit()
            
            user_id = cursor.lastrowid
            return jsonify({
                'message': 'User created successfully',
                'user_id': user_id,
                'status': 'success'
            }), 201
        except Error as e:
            if "Duplicate entry" in str(e):
                return jsonify({'error': 'Username or email already exists', 'status': 'error'}), 409
            return jsonify({'error': str(e), 'status': 'error'}), 500
        finally:
            connection.close()
    return jsonify({'error': 'Database connection failed', 'status': 'error'}), 500

@app.route('/api/messages', methods=['GET'])
def get_messages():
    """Get all messages with user information"""
    connection = get_db_connection()
    if connection:
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT m.id, m.message, m.created_at, u.username
                FROM messages m
                JOIN users u ON m.user_id = u.id
                ORDER BY m.created_at DESC
            """)
            messages = cursor.fetchall()
            
            # Convert datetime objects to strings
            for message in messages:
                if message['created_at']:
                    message['created_at'] = message['created_at'].isoformat()
            
            return jsonify({'messages': messages, 'status': 'success'})
        except Error as e:
            return jsonify({'error': str(e), 'status': 'error'}), 500
        finally:
            connection.close()
    return jsonify({'error': 'Database connection failed', 'status': 'error'}), 500

@app.route('/api/messages', methods=['POST'])
def create_message():
    """Create a new message"""
    data = request.get_json()
    
    if not data or 'user_id' not in data or 'message' not in data:
        return jsonify({'error': 'User ID and message are required', 'status': 'error'}), 400
    
    connection = get_db_connection()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO messages (user_id, message) VALUES (%s, %s)",
                (data['user_id'], data['message'])
            )
            connection.commit()
            
            message_id = cursor.lastrowid
            return jsonify({
                'message': 'Message created successfully',
                'message_id': message_id,
                'status': 'success'
            }), 201
        except Error as e:
            return jsonify({'error': str(e), 'status': 'error'}), 500
        finally:
            connection.close()
    return jsonify({'error': 'Database connection failed', 'status': 'error'}), 500

@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    connection = get_db_connection()
    if connection:
        connection.close()
        return jsonify({'status': 'healthy', 'database': 'connected'})
    return jsonify({'status': 'unhealthy', 'database': 'disconnected'}), 500

if __name__ == '__main__':
    # Initialize database on startup
    init_database()
    
    # Run the Flask app
    app.run(
        host='0.0.0.0',  # Allow external connections
        port=5000,
        debug=True
    )
