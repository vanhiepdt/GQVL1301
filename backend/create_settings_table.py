"""
Script để tạo bảng settings và seed dữ liệu mặc định
"""

from app.db.base import SessionLocal, engine, Base
from app.models import Settings
from datetime import datetime

def create_settings_table():
    print("=" * 60)
    print("🗄️  CREATING SETTINGS TABLE")
    print("=" * 60)
    
    # Create table
    print("\n🔨 Creating settings table...")
    Base.metadata.create_all(bind=engine, tables=[Settings.__table__])
    print("✅ Settings table created!")
    
    # Seed default data
    print("\n🌱 Seeding default settings...")
    db = SessionLocal()
    
    try:
        # Check if setting already exists
        existing = db.query(Settings).filter(Settings.key == "days_before_disbursement").first()
        
        if not existing:
            setting = Settings(
                key="days_before_disbursement",
                value="3",
                description="Số ngày trước ngày giải ngân để tính ngày hợp đồng mặc định",
                updated_at=datetime.utcnow()
            )
            db.add(setting)
            db.commit()
            print("   ✓ Created setting: days_before_disbursement = 3")
        else:
            print("   ⊙ Setting already exists")
        
        print("\n" + "=" * 60)
        print("🎉 SETTINGS TABLE SETUP COMPLETE!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        db.rollback()
        return False
    finally:
        db.close()
    
    return True

if __name__ == "__main__":
    create_settings_table()

