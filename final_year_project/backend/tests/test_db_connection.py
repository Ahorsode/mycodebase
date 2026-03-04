"""Database connection test script"""
import asyncio
import sys
import os
from pathlib import Path

# Add the backend directory to Python path
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))

from sqlalchemy import text
from sqlalchemy.exc import OperationalError, SQLAlchemyError
from config.database import engine, AsyncSessionLocal
from config.settings import Settings


async def test_database_connection():
    """Test database connection and basic operations"""
    settings = Settings()
    
    print("=" * 60)
    print("DATABASE CONNECTION TEST")
    print("=" * 60)
    print(f"\nApp Name: {settings.APP_NAME}")
    print(f"Database Host: {settings.DB_HOST}")
    print(f"Database Port: {settings.DB_PORT}")
    print(f"Database Name: {settings.DB_NAME}")
    print(f"Database User: {settings.DB_USER}")
    print("-" * 60)
    
    try:
        # Test 1: Engine connection
        print("\n[TEST 1] Testing database engine connection...")
        async with engine.connect() as conn:
            result = await conn.execute(text("SELECT 1"))
            print("✓ Engine connection successful!")
            
        # Test 2: Session creation
        print("\n[TEST 2] Testing session creation...")
        async with AsyncSessionLocal() as session:
            print("✓ Session created successfully!")
            
            # Test 3: Query execution
            print("\n[TEST 3] Testing query execution...")
            result = await session.execute(text("SELECT DATABASE() as db_name"))
            db_name = result.scalar()
            print(f"✓ Connected to database: {db_name}")
            
            # Test 4: Check if tables exist
            print("\n[TEST 4] Checking for existing tables...")
            result = await session.execute(text("""
                SELECT TABLE_NAME 
                FROM information_schema.TABLES 
                WHERE TABLE_SCHEMA = :db_name
                ORDER BY TABLE_NAME
            """), {"db_name": settings.DB_NAME})
            
            tables = [row[0] for row in result.fetchall()]
            
            if tables:
                print(f"✓ Found {len(tables)} tables:")
                for table in tables:
                    print(f"  - {table}")
            else:
                print("⚠ No tables found. Database schema may not be initialized.")
                print("  Run the schema.sql file to create tables.")
            
            # Test 5: Check database version
            print("\n[TEST 5] Checking MySQL version...")
            result = await session.execute(text("SELECT VERSION() as version"))
            version = result.scalar()
            print(f"✓ MySQL Version: {version}")
            
        print("\n" + "=" * 60)
        print("ALL TESTS PASSED! ✓")
        print("=" * 60)
        print("\nDatabase connection is working correctly.")
        return True
        
    except OperationalError as e:
        print("\n" + "=" * 60)
        print("CONNECTION FAILED! ✗")
        print("=" * 60)
        print(f"\nError: {str(e)}")
        print("\nPossible issues:")
        print("  1. MySQL server is not running")
        print("  2. Incorrect database credentials")
        print("  3. Database does not exist")
        print("  4. Firewall blocking connection")
        print("\nPlease check your .env file and database configuration.")
        return False
        
    except SQLAlchemyError as e:
        print("\n" + "=" * 60)
        print("DATABASE ERROR! ✗")
        print("=" * 60)
        print(f"\nError: {str(e)}")
        return False
        
    except Exception as e:
        print("\n" + "=" * 60)
        print("UNEXPECTED ERROR! ✗")
        print("=" * 60)
        print(f"\nError: {str(e)}")
        return False
    
    finally:
        # Close engine
        await engine.dispose()


async def test_models_import():
    """Test if all models can be imported successfully"""
    print("\n" + "=" * 60)
    print("MODELS IMPORT TEST")
    print("=" * 60)
    
    try:
        print("\n[TEST] Importing all models...")
        from models import (
            User, Event, Category, Ticket, Registration, Payment,
            ChatMessage, Poll, PollResponse, Badge, UserBadge,
            UserPreference, AnalyticsLog, Promotion, EventCommunityAccess,
            GuestSession, LoginLog, GuestEventTracking
        )
        print("✓ All models imported successfully!")
        
        # Count models
        models = [
            User, Event, Category, Ticket, Registration, Payment,
            ChatMessage, Poll, PollResponse, Badge, UserBadge,
            UserPreference, AnalyticsLog, Promotion, EventCommunityAccess,
            GuestSession, LoginLog, GuestEventTracking
        ]
        print(f"✓ Total models loaded: {len(models)}")
        
        return True
        
    except ImportError as e:
        print(f"✗ Import failed: {str(e)}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")
        return False


async def main():
    """Run all tests"""
    print("\n")
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "PRESTIGE EVENTS - DATABASE TEST" + " " * 16 + "║")
    print("╚" + "═" * 58 + "╝")
    
    # Test models import
    models_ok = await test_models_import()
    
    # Test database connection
    db_ok = await test_database_connection()
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print(f"Models Import: {'✓ PASS' if models_ok else '✗ FAIL'}")
    print(f"Database Connection: {'✓ PASS' if db_ok else '✗ FAIL'}")
    print("=" * 60)
    
    if models_ok and db_ok:
        print("\n✓ All systems operational!")
        sys.exit(0)
    else:
        print("\n✗ Some tests failed. Please check the errors above.")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
