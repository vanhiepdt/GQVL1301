"""add cloud storage urls

Revision ID: 004
Revises: 003
Create Date: 2026-01-12

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '004'
down_revision = '003'
branch_labels = None
depends_on = None


def upgrade():
    # Add pdf_url and docx_url columns
    op.add_column('contracts', sa.Column('pdf_url', sa.Text(), nullable=True))
    op.add_column('contracts', sa.Column('docx_url', sa.Text(), nullable=True))


def downgrade():
    # Remove pdf_url and docx_url columns
    op.drop_column('contracts', 'docx_url')
    op.drop_column('contracts', 'pdf_url')

