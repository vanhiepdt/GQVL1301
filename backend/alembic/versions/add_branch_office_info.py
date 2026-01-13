"""add branch_office_info to contracts

Revision ID: add_branch_office_info
Revises: 
Create Date: 2026-01-12

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = 'add_branch_office_info'
down_revision = None  # Update this if you have previous migrations
branch_labels = None
depends_on = None


def upgrade():
    # Add branch_office_info column to contracts table
    op.add_column('contracts', sa.Column('branch_office_info', postgresql.JSONB(astext_type=sa.Text()), nullable=True))
    
    # Set default value for existing rows
    op.execute("""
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
    """)
    
    # Make column not nullable after setting defaults
    op.alter_column('contracts', 'branch_office_info', nullable=False)


def downgrade():
    # Remove branch_office_info column
    op.drop_column('contracts', 'branch_office_info')

