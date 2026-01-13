"""add file paths to contracts

Revision ID: 003
Revises: 002
Create Date: 2024-01-12

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '003'
down_revision = '002'
branch_labels = None
depends_on = None


def upgrade():
    # Add pdf_path and docx_path columns to contracts table
    op.add_column('contracts', sa.Column('pdf_path', sa.String(length=255), nullable=True))
    op.add_column('contracts', sa.Column('docx_path', sa.String(length=255), nullable=True))


def downgrade():
    # Remove pdf_path and docx_path columns
    op.drop_column('contracts', 'docx_path')
    op.drop_column('contracts', 'pdf_path')

