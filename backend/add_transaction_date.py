"""
Migration script to add transaction_date column to contracts table
"""

import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def add_transaction_date_column():
    """Add transaction_date column to contracts table"""
    try:
        # Get database URL from environment
        database_url = os.getenv('DATABASE_URL')

        # Connect to database
        conn = psycopg2.connect(database_url)
        cursor = conn.cursor()
        
        print("Adding contract_date and transaction_date columns to contracts table...")

        # Add contract_date column
        cursor.execute("""
            ALTER TABLE contracts
            ADD COLUMN IF NOT EXISTS contract_date DATE;
        """)

        # Add transaction_date column
        cursor.execute("""
            ALTER TABLE contracts
            ADD COLUMN IF NOT EXISTS transaction_date DATE;
        """)

        conn.commit()
        print("✅ Successfully added contract_date and transaction_date columns!")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        raise

if __name__ == "__main__":
    add_transaction_date_column()

