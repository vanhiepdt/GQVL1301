"""
Migration script to restructure BranchOffice as master data

Changes:
1. Drop old branch_offices table (history table)
2. Create new branch_offices table (master data)
   - Add code, province_id, representatives (JSONB)
   - Remove created_by, created_at, updated_at
   - Remove old representative fields
3. Update communes table
   - Add branch_office_id column
   - Remove province_id column (after data migration)
"""

from sqlalchemy import create_engine, text
from app.core.config import settings
import sys

def migrate():
    """Run migration"""
    engine = create_engine(settings.DATABASE_URL)
    
    try:
        with engine.begin() as conn:
            print("\n🔄 Starting migration...")
            
            # Step 1: Drop old branch_offices table
            print("\n1️⃣  Dropping old branch_offices table...")
            conn.execute(text("DROP TABLE IF EXISTS branch_offices CASCADE"))
            print("   ✓ Dropped old branch_offices table")
            
            # Step 2: Create new branch_offices table
            print("\n2️⃣  Creating new branch_offices table...")
            conn.execute(text("""
                CREATE TABLE branch_offices (
                    id SERIAL PRIMARY KEY,
                    code VARCHAR(10) UNIQUE NOT NULL,
                    name VARCHAR(255) NOT NULL,
                    address VARCHAR(500) NOT NULL,
                    phone VARCHAR(20) NOT NULL,
                    representatives JSONB NOT NULL DEFAULT '[]'::jsonb,
                    province_id INTEGER NOT NULL REFERENCES provinces(id) ON DELETE CASCADE
                )
            """))
            conn.execute(text("CREATE INDEX ix_branch_offices_id ON branch_offices(id)"))
            conn.execute(text("CREATE INDEX ix_branch_offices_code ON branch_offices(code)"))
            print("   ✓ Created new branch_offices table")
            
            # Step 3: Add branch_office_id to communes
            print("\n3️⃣  Adding branch_office_id to communes...")
            conn.execute(text("""
                ALTER TABLE communes 
                ADD COLUMN branch_office_id INTEGER
            """))
            print("   ✓ Added branch_office_id column")
            
            # Step 4: Check if there are any provinces
            result = conn.execute(text("SELECT COUNT(*) FROM provinces"))
            province_count = result.scalar()
            
            if province_count == 0:
                print("\n⚠️  No provinces found. Creating default province...")
                conn.execute(text("""
                    INSERT INTO provinces (code, name) 
                    VALUES ('P001', 'Tỉnh mặc định')
                """))
                print("   ✓ Created default province")
            
            # Step 5: Get first province
            result = conn.execute(text("SELECT id FROM provinces LIMIT 1"))
            province_id = result.scalar()
            
            # Step 6: Create default branch office
            print("\n4️⃣  Creating default branch office...")
            conn.execute(text("""
                INSERT INTO branch_offices (code, name, address, phone, representatives, province_id)
                VALUES (
                    'BO001',
                    'Phòng giao dịch mặc định',
                    'Địa chỉ mặc định',
                    '0000000000',
                    '[]'::jsonb,
                    :province_id
                )
            """), {"province_id": province_id})
            print("   ✓ Created default branch office")
            
            # Step 7: Get default branch office id
            result = conn.execute(text("SELECT id FROM branch_offices WHERE code = 'BO001'"))
            branch_office_id = result.scalar()
            
            # Step 8: Update all communes to use default branch office
            print("\n5️⃣  Migrating communes to default branch office...")
            conn.execute(text("""
                UPDATE communes 
                SET branch_office_id = :branch_office_id
            """), {"branch_office_id": branch_office_id})
            print("   ✓ Updated all communes")
            
            # Step 9: Make branch_office_id NOT NULL
            print("\n6️⃣  Making branch_office_id NOT NULL...")
            conn.execute(text("""
                ALTER TABLE communes 
                ALTER COLUMN branch_office_id SET NOT NULL
            """))
            print("   ✓ Set branch_office_id as NOT NULL")
            
            # Step 10: Add foreign key constraint
            print("\n7️⃣  Adding foreign key constraint...")
            conn.execute(text("""
                ALTER TABLE communes 
                ADD CONSTRAINT fk_communes_branch_office 
                FOREIGN KEY (branch_office_id) 
                REFERENCES branch_offices(id) 
                ON DELETE CASCADE
            """))
            print("   ✓ Added foreign key constraint")
            
            # Step 11: Drop province_id from communes
            print("\n8️⃣  Dropping province_id from communes...")
            conn.execute(text("""
                ALTER TABLE communes 
                DROP COLUMN IF EXISTS province_id CASCADE
            """))
            print("   ✓ Dropped province_id column")
            
            print("\n✅ Migration completed successfully!")
            
    except Exception as e:
        print(f"\n❌ Migration failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    migrate()

