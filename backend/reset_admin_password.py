"""
Reset admin password với bcrypt mới
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy import create_engine, text
from app.core.config import settings
from app.core.security import get_password_hash


def reset_admin_password():
    """Reset admin password"""
    
    print("=" * 70)
    print("🔐 RESET ADMIN PASSWORD")
    print("=" * 70)
    print()
    
    try:
        # Connect to database
        print("📝 Connecting to database...")
        engine = create_engine(settings.DATABASE_URL)
        
        # Hash new password
        new_password = "admin123"
        hashed_password = get_password_hash(new_password)
        
        print(f"🔒 New password: {new_password}")
        print(f"🔑 Hashed: {hashed_password[:50]}...")
        print()
        
        # Update admin password
        print("💾 Updating admin password...")
        with engine.connect() as conn:
            result = conn.execute(
                text("UPDATE users SET hashed_password = :password WHERE username = 'admin'"),
                {"password": hashed_password}
            )
            conn.commit()
            
            if result.rowcount > 0:
                print(f"✅ Updated {result.rowcount} user(s)")
            else:
                print("⚠️  No admin user found")
        
        print()
        print("=" * 70)
        print("🎉 SUCCESS!")
        print("=" * 70)
        print()
        print("📝 LOGIN CREDENTIALS:")
        print(f"   Username: admin")
        print(f"   Password: {new_password}")
        print()
        
    except Exception as e:
        print()
        print("=" * 70)
        print("❌ ERROR")
        print("=" * 70)
        print(f"Error: {e}")
        print()
        
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    reset_admin_password()

