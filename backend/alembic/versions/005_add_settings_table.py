"""Add settings table

Revision ID: 005
Revises: 004
Create Date: 2026-01-12

"""
from alembic import op
import sqlalchemy as sa
from datetime import datetime


# revision identifiers, used by Alembic.
revision = '005'
down_revision = '004'
branch_labels = None
depends_on = None


def upgrade():
    # Create settings table
    op.create_table(
        'settings',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('key', sa.String(length=100), nullable=False),
        sa.Column('value', sa.String(length=500), nullable=False),
        sa.Column('description', sa.String(length=500), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_settings_id'), 'settings', ['id'], unique=False)
    op.create_index(op.f('ix_settings_key'), 'settings', ['key'], unique=True)
    
    # Insert default settings
    op.execute(f"""
        INSERT INTO settings (key, value, description, updated_at)
        VALUES 
        ('days_before_disbursement', '3', 'Số ngày trước ngày giải ngân để tính ngày hợp đồng mặc định', '{datetime.utcnow().isoformat()}')
    """)


def downgrade():
    # Drop settings table
    op.drop_index(op.f('ix_settings_key'), table_name='settings')
    op.drop_index(op.f('ix_settings_id'), table_name='settings')
    op.drop_table('settings')

