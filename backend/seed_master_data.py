"""
Script để seed dữ liệu master data (Tỉnh, Xã, Thôn)
"""

from app.db.base import SessionLocal
from app.models import Province, Commune, Village

def seed_master_data():
    print("=" * 60)
    print("🌱 SEEDING MASTER DATA")
    print("=" * 60)
    
    db = SessionLocal()
    
    try:
        # 1. Create Province
        print("\n🏙️  Creating province...")
        
        province = db.query(Province).filter(Province.code == "P001").first()
        if not province:
            province = Province(
                code="P001",
                name="Tỉnh ABC"
            )
            db.add(province)
            db.commit()
            db.refresh(province)
            print("   ✓ Created province: Tỉnh ABC")
        else:
            print("   ⊙ Province already exists")
        
        # 2. Create Commune
        print("\n🏘️  Creating commune...")
        
        commune = db.query(Commune).filter(Commune.code == "C001").first()
        if not commune:
            commune = Commune(
                code="C001",
                name="Xã XYZ",
                province_id=province.id
            )
            db.add(commune)
            db.commit()
            db.refresh(commune)
            print("   ✓ Created commune: Xã XYZ")
        else:
            print("   ⊙ Commune already exists")
        
        # 3. Create Villages
        print("\n🏡 Creating villages...")
        
        villages_data = [
            {"code": "V001", "name": "Thôn 1", "disbursement_day": 5},
            {"code": "V002", "name": "Thôn 2", "disbursement_day": 15},
            {"code": "V003", "name": "Thôn 3", "disbursement_day": 25},
        ]
        
        for village_data in villages_data:
            village = db.query(Village).filter(Village.code == village_data["code"]).first()
            if not village:
                village = Village(
                    code=village_data["code"],
                    name=village_data["name"],
                    commune_id=commune.id,
                    disbursement_day=village_data["disbursement_day"]
                )
                db.add(village)
                print(f"   ✓ Created village: {village_data['name']} (Ngày giải ngân: {village_data['disbursement_day']})")
            else:
                print(f"   ⊙ Village {village_data['name']} already exists")
        
        db.commit()
        
        print("\n" + "=" * 60)
        print("🎉 MASTER DATA SEEDING COMPLETE!")
        print("=" * 60)
        print("\n📊 Summary:")
        print(f"   Provinces: {db.query(Province).count()}")
        print(f"   Communes: {db.query(Commune).count()}")
        print(f"   Villages: {db.query(Village).count()}")
        print()
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        db.rollback()
        return False
    finally:
        db.close()

if __name__ == "__main__":
    success = seed_master_data()
    exit(0 if success else 1)

