"""
Script để test kết nối PostgreSQL database
"""

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

def test_database():
    print("=" * 60)
    print("🗄️  TESTING DATABASE CONNECTION")
    print("=" * 60)
    
    print(f"\n📝 Database URL: {DATABASE_URL}")
    
    try:
        # Create engine
        print("\n🔌 Connecting to database...")
        engine = create_engine(DATABASE_URL)
        
        # Test connection
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version();"))
            version = result.fetchone()[0]
            
            print("✅ Connection successful!")
            print(f"\n📊 PostgreSQL Version:")
            print(f"   {version}")
            
            # Test database name
            result = conn.execute(text("SELECT current_database();"))
            db_name = result.fetchone()[0]
            print(f"\n📁 Current Database: {db_name}")
            
            # Test user
            result = conn.execute(text("SELECT current_user;"))
            user = result.fetchone()[0]
            print(f"👤 Current User: {user}")
        
        print("\n" + "=" * 60)
        print("🎉 DATABASE CONNECTION SUCCESSFUL!")
        print("=" * 60)
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        print("\n💡 Kiểm tra:")
        print("   1. PostgreSQL đã chạy chưa?")
        print("   2. Database 'gqvl' đã được tạo chưa?")
        print("   3. DATABASE_URL trong .env đúng chưa?")
        return False

if __name__ == "__main__":
    success = test_database()
    exit(0 if success else 1)

