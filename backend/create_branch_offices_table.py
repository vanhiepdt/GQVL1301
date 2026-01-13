"""
Create branch_offices table
"""

from app.db.base import Base, engine
from app.models import BranchOffice

def create_table():
    """Create branch_offices table"""
    print("📝 Creating branch_offices table...")
    Base.metadata.create_all(bind=engine, tables=[BranchOffice.__table__])
    print("✅ Table created successfully!")

if __name__ == "__main__":
    create_table()

