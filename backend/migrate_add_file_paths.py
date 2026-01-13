"""
Migration script to add pdf_path and docx_path columns to contracts table
"""

from sqlalchemy import create_engine, text
from app.core.config import settings

def migrate():
    """Add pdf_path and docx_path columns"""
    engine = create_engine(settings.DATABASE_URL)
    
    with engine.connect() as conn:
        # Check if columns already exist
        result = conn.execute(text("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_name='contracts' AND column_name IN ('pdf_path', 'docx_path')
        """))
        
        existing_columns = [row[0] for row in result]
        
        # Add pdf_path if not exists
        if 'pdf_path' not in existing_columns:
            print("Adding pdf_path column...")
            conn.execute(text("""
                ALTER TABLE contracts 
                ADD COLUMN pdf_path VARCHAR(255)
            """))
            conn.commit()
            print("✅ pdf_path column added")
        else:
            print("⚠️  pdf_path column already exists")
        
        # Add docx_path if not exists
        if 'docx_path' not in existing_columns:
            print("Adding docx_path column...")
            conn.execute(text("""
                ALTER TABLE contracts 
                ADD COLUMN docx_path VARCHAR(255)
            """))
            conn.commit()
            print("✅ docx_path column added")
        else:
            print("⚠️  docx_path column already exists")
    
    print("\n✅ Migration completed!")

if __name__ == "__main__":
    migrate()

