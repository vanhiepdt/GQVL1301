"""
Script để seed dữ liệu ban đầu vào database
"""

from app.db.base import SessionLocal
from app.models import Role, User, Branch
from app.core.security import get_password_hash
from app.core.constants import UserRole

def seed_data():
    print("=" * 60)
    print("🌱 SEEDING DATABASE")
    print("=" * 60)
    
    db = SessionLocal()
    
    try:
        # 1. Create Roles
        print("\n📋 Creating roles...")
        
        admin_role = db.query(Role).filter(Role.name == UserRole.ADMIN).first()
        if not admin_role:
            admin_role = Role(
                name=UserRole.ADMIN,
                description="Administrator - Full access"
            )
            db.add(admin_role)
            print("   ✓ Created ADMIN role")
        else:
            print("   ⊙ ADMIN role already exists")
        
        user_role = db.query(Role).filter(Role.name == UserRole.USER).first()
        if not user_role:
            user_role = Role(
                name=UserRole.USER,
                description="Regular user - Create contracts"
            )
            db.add(user_role)
            print("   ✓ Created USER role")
        else:
            print("   ⊙ USER role already exists")
        
        db.commit()
        db.refresh(admin_role)
        db.refresh(user_role)
        
        # 2. Create default Branch
        print("\n🏢 Creating default branch...")
        
        default_branch = db.query(Branch).filter(Branch.code == "PGD001").first()
        if not default_branch:
            default_branch = Branch(
                code="PGD001",
                name="Phòng Giao Dịch Trung Tâm",
                address="123 Đường ABC, Quận XYZ, TP. HCM",
                phone="0123456789",
                fax="0123456788"
            )
            db.add(default_branch)
            db.commit()
            db.refresh(default_branch)
            print("   ✓ Created default branch")
        else:
            print("   ⊙ Default branch already exists")
        
        # 3. Create Admin User
        print("\n👤 Creating admin user...")
        
        admin_user = db.query(User).filter(User.username == "admin").first()
        if not admin_user:
            admin_user = User(
                username="admin",
                email="admin@gqvl.com",
                full_name="Administrator",
                hashed_password=get_password_hash("admin123"),
                role_id=admin_role.id,
                branch_id=default_branch.id,
                is_active=True
            )
            db.add(admin_user)
            db.commit()
            print("   ✓ Created admin user")
            print("   📧 Email: admin@gqvl.com")
            print("   🔑 Password: admin123")
        else:
            print("   ⊙ Admin user already exists")
        
        # 4. Create Test User
        print("\n👤 Creating test user...")
        
        test_user = db.query(User).filter(User.username == "user1").first()
        if not test_user:
            test_user = User(
                username="user1",
                email="user1@gqvl.com",
                full_name="Nguyễn Văn A",
                hashed_password=get_password_hash("user123"),
                role_id=user_role.id,
                branch_id=default_branch.id,
                is_active=True
            )
            db.add(test_user)
            db.commit()
            print("   ✓ Created test user")
            print("   📧 Email: user1@gqvl.com")
            print("   🔑 Password: user123")
        else:
            print("   ⊙ Test user already exists")
        
        print("\n" + "=" * 60)
        print("🎉 SEEDING COMPLETE!")
        print("=" * 60)
        print("\n📝 Login credentials:")
        print("   Admin: admin / admin123")
        print("   User:  user1 / user123")
        print()
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        db.rollback()
        return False
    finally:
        db.close()

if __name__ == "__main__":
    success = seed_data()
    exit(0 if success else 1)

