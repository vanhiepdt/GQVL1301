"""
Script để tạo tất cả database tables
"""

from app.db.base import Base, engine
from app.models import (
    User, Role, Province, Commune, Village,
    Branch, Contract, ContractNumber
)

def create_tables():
    print("=" * 60)
    print("🗄️  CREATING DATABASE TABLES")
    print("=" * 60)
    
    print("\n📋 Models to create:")
    print("   - Role")
    print("   - User")
    print("   - Province")
    print("   - Commune")
    print("   - Village")
    print("   - Branch")
    print("   - ContractNumber")
    print("   - Contract")
    
    print("\n🔨 Creating tables...")
    
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ All tables created successfully!")
        
        print("\n📊 Tables in database:")
        from sqlalchemy import inspect
        inspector = inspect(engine)
        for table_name in inspector.get_table_names():
            print(f"   ✓ {table_name}")
        
        print("\n" + "=" * 60)
        print("🎉 DATABASE SETUP COMPLETE!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = create_tables()
    exit(0 if success else 1)

