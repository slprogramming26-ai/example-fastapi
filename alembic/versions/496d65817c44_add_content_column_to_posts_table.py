"""add content column to posts table

Revision ID: 496d65817c44
Revises: f09355f810c8
Create Date: 2026-04-06 11:38:26.193531

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '496d65817c44'
down_revision: Union[str, Sequence[str], None] = 'f09355f810c8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("content", sa.String(), nullable= False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "content")
    pass
