"""Complete system startup script for Prestige Events"""
import subprocess
import sys
import time
import os
from pathlib import Path

def start_backend():
    """Start the backend API server"""
    print("Starting Backend API Server...")
    backend_dir = Path("backend")
    if backend_dir.exists():
        try:
            subprocess.Popen([
                sys.executable, "start.py"
            ], cwd=backend_dir, shell=True)
            print("OK Backend API Server started on http://localhost:8000")
            return True
        except Exception as e:
            print(f"FAILED Failed to start backend: {e}")
            return False
    else:
        print("FAILED Backend directory not found")
        return False

def start_frontend_service(port, name, directory):
    """Start a frontend service"""
    frontend_path = Path(f"frontend/{directory}")
    if frontend_path.exists():
        try:
            print(f"Starting {name} on port {port}...")
            subprocess.Popen([
                sys.executable, "-m", "http.server", str(port)
            ], cwd=frontend_path, shell=True)
            print(f"OK {name} started on http://localhost:{port}")
            return True
        except Exception as e:
            print(f"FAILED Failed to start {name}: {e}")
            return False
    else:
        print(f"FAILED {directory} directory not found")
        return False

def main():
    print("=" * 70)
    print("PRESTIGE EVENTS - COMPLETE SYSTEM STARTUP")
    print("=" * 70)
    
    # Start backend first
    if start_backend():
        time.sleep(3)  # Give backend time to start
    
    # Start frontend services
    services = [
        (3000, "Main Website", "public"),
        (3001, "Admin Panel", "admin"),
        (3002, "Organizer Panel", "organizer")
    ]
    
    for port, name, directory in services:
        start_frontend_service(port, name, directory)
        time.sleep(1)
    
    print("\n" + "=" * 70)
    print("SYSTEM STARTUP COMPLETE")
    print("=" * 70)
    print("\nACCESS YOUR APPLICATIONS:")
    print("Main Website:     http://localhost:3000")
    print("Admin Panel:      http://localhost:3001/index3.html")
    print("Organizer Panel:  http://localhost:3002/index.html")
    print("API Documentation: http://localhost:8000/docs")
    print("Database Admin:   http://localhost/phpmyadmin")
    
    print("\nQUICK START:")
    print("1. Open your web browser")
    print("2. Go to http://localhost:3000 for the main website")
    print("3. Go to http://localhost:3001/index3.html for admin")
    print("4. Go to http://localhost:3002/index.html for organizer")
    
    print("\nIMPORTANT:")
    print("* Make sure XAMPP MySQL is running")
    print("* All services are running in the background")
    print("* Press Ctrl+C to exit this script")
    print("=" * 70)

if __name__ == "__main__":
    main()
