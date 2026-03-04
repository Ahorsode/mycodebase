"""Complete startup script for Prestige Events System"""
import subprocess
import sys
import time
import os
from pathlib import Path

def print_banner():
    print("=" * 80)
    print("PRESTIGE EVENTS - COMPLETE SYSTEM STARTUP")
    print("=" * 80)
    print("\nStarting all services...")
    print("   This will start:")
    print("   * Backend API Server (Port 8000)")
    print("   * Main Website (Port 3000)")
    print("   * Admin Panel (Port 3001)")
    print("   * Organizer Panel (Port 3002)")
    print("\n" + "=" * 80)

def start_backend():
    """Start the backend API server"""
    print("\nStarting Backend API Server...")
    backend_dir = Path("backend")
    if backend_dir.exists():
        try:
            # Start backend in background
            subprocess.Popen([
                sys.executable, "start.py"
            ], cwd=backend_dir, shell=True)
            print("   OK Backend API Server started on http://localhost:8000")
            return True
        except Exception as e:
            print(f"   FAILED Failed to start backend: {e}")
            return False
    else:
        print("   FAILED Backend directory not found")
        return False

def start_frontend(port, name, directory):
    """Start a frontend server"""
    frontend_path = Path(f"frontend/{directory}")
    if frontend_path.exists():
        try:
            subprocess.Popen([
                sys.executable, "-m", "http.server", str(port)
            ], cwd=frontend_path, shell=True)
            print(f"   OK {name} started on http://localhost:{port}")
            return True
        except Exception as e:
            print(f"   FAILED Failed to start {name}: {e}")
            return False
    else:
        print(f"   FAILED {directory} directory not found")
        return False

def print_access_info():
    print("\n" + "=" * 80)
    print("YOUR PRESTIGE EVENTS SYSTEM IS READY!")
    print("=" * 80)
    print("\nACCESS YOUR APPLICATIONS:")
    print("   Main Website:     http://localhost:3000")
    print("   Admin Panel:      http://localhost:3001")
    print("   Organizer Panel:  http://localhost:3002")
    print("   API Documentation: http://localhost:8000/docs")
    print("   Database Admin:   http://localhost/phpmyadmin")
    
    print("\nQUICK START GUIDE:")
    print("   1. Open your web browser")
    print("   2. Go to http://localhost:3000 for the main website")
    print("   3. Go to http://localhost:3001 for admin access")
    print("   4. Go to http://localhost:3002 for organizer dashboard")
    
    print("\nIMPORTANT:")
    print("   * Make sure XAMPP MySQL is running")
    print("   * All services are running in the background")
    print("   * Press Ctrl+C to stop this script (services will continue)")
    print("   * To stop all services, close all terminal windows")
    print("\n" + "=" * 80)

def main():
    print_banner()
    
    # Start all services
    services_started = 0
    
    if start_backend():
        services_started += 1
        time.sleep(2)  # Give backend time to start
    
    if start_frontend(3000, "Main Website", "public"):
        services_started += 1
    
    if start_frontend(3001, "Admin Panel", "admin"):
        services_started += 1
    
    if start_frontend(3002, "Organizer Panel", "organizer"):
        services_started += 1
    
    print(f"\nStarted {services_started}/4 services successfully!")
    
    if services_started > 0:
        print_access_info()
        
        # Keep script running
        try:
            print("\nServices are running... Press Ctrl+C to exit this script")
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\nStartup script stopped. Services are still running in background.")
            print("   To stop all services, close all terminal windows.")
    else:
        print("\nNo services could be started. Please check your setup.")

if __name__ == "__main__":
    main()
