"""
Add branch_office_info column to contracts table
"""

from sqlalchemy import create_engine, text
from app.core.config import settings

def add_branch_office_column():
    """Add branch_office_info column to contracts table"""
    engine = create_engine(settings.DATABASE_URL)
    
    with engine.connect() as conn:
        # Check if column exists
        result = conn.execute(text("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_name='contracts' AND column_name='branch_office_info'
        """))
        
        if result.fetchone():
            print("✅ Column 'branch_office_info' already exists")
            return
        
        # Add column
        print("📝 Adding column 'branch_office_info'...")
        conn.execute(text("""
            ALTER TABLE contracts 
            ADD COLUMN branch_office_info JSONB
        """))
        
        # Set default value for existing rows
        print("📝 Setting default values for existing rows...")
        conn.execute(text("""
            UPDATE contracts 
            SET branch_office_info = '{
                "name": "Phòng Giao Dịch Trung Tâm",
                "address": "",
                "phone": "",
                "representative_name": "",
                "representative_position": "",
                "has_authorization": false,
                "authorization_number": null
            }'::jsonb
            WHERE branch_office_info IS NULL
        """))
        
        # Make column not nullable
        print("📝 Making column NOT NULL...")
        conn.execute(text("""
            ALTER TABLE contracts 
            ALTER COLUMN branch_office_info SET NOT NULL
        """))
        
        conn.commit()
        print("✅ Column added successfully!")

if __name__ == "__main__":
    add_branch_office_column()

