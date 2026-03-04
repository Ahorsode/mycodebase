"""Start frontend services properly"""
import subprocess
import sys
import time
from pathlib import Path

def start_frontend_service(port, name, directory):
    """Start a frontend service"""
    frontend_path = Path(f"frontend/{directory}")
    if frontend_path.exists():
        try:
            print(f"Starting {name} on port {port}...")
            subprocess.Popen([
                sys.executable, "-m", "http.server", str(port)
            ], cwd=frontend_path, shell=True)
            print(f"✓ {name} started on http://localhost:{port}")
            return True
        except Exception as e:
            print(f"✗ Failed to start {name}: {e}")
            return False
    else:
        print(f"✗ Directory {directory} not found")
        return False

def main():
    print("=" * 60)
    print("STARTING FRONTEND SERVICES")
    print("=" * 60)
    
    services = [
        (3000, "Main Website", "public"),
        (3001, "Admin Panel", "admin"),
        (3002, "Organizer Panel", "organizer")
    ]
    
    for port, name, directory in services:
        start_frontend_service(port, name, directory)
        time.sleep(1)
    
    print("\n" + "=" * 60)
    print("FRONTEND SERVICES STARTED")
    print("=" * 60)
    print("Main Website: http://localhost:3000")
    print("Admin Panel: http://localhost:3001")
    print("Organizer Panel: http://localhost:3002")
    print("=" * 60)

if __name__ == "__main__":
    main()
