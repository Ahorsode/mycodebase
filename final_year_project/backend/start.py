"""Simple startup script for the Prestige Events API"""
import uvicorn
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

if __name__ == "__main__":
    print("=" * 70)
    print("PRESTIGE EVENTS - COMPLETE SYSTEM STARTING")
    print("=" * 70)
    print("\nBACKEND API SERVER")
    print("   API Server: http://localhost:8000")
    print("   API Documentation: http://localhost:8000/docs")
    print("   Health Check: http://localhost:8000/health")
    
    print("\nFRONTEND APPLICATIONS")
    print("   Main Website: http://localhost:3000")
    print("   Admin Panel: http://localhost:3001")
    print("   Organizer Panel: http://localhost:3002")
    
    print("\nDATABASE")
    print("   phpMyAdmin: http://localhost/phpmyadmin")
    print("   Database: prestige_events (XAMPP MySQL)")
    
    print("\nQUICK ACCESS LINKS")
    print("   * Main Website: http://localhost:3000")
    print("   * Admin Login: http://localhost:3001")
    print("   * Organizer Dashboard: http://localhost:3002")
    print("   * API Docs: http://localhost:8000/docs")
    
    print("\nIMPORTANT NOTES")
    print("   * Make sure XAMPP MySQL is running")
    print("   * Start frontend servers separately:")
    print("     - Main: cd frontend/public && python -m http.server 3000")
    print("     - Admin: cd frontend/admin && python -m http.server 3001")
    print("     - Organizer: cd frontend/organizer && python -m http.server 3002")
    print("\nPress Ctrl+C to stop the API server")
    print("=" * 70)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
