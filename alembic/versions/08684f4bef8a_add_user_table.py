"""add user table

Revision ID: 08684f4bef8a
Revises: 496d65817c44
Create Date: 2026-04-06 12:01:31.885155

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '08684f4bef8a'
down_revision: Union[str, Sequence[str], None] = '496d65817c44'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("users",
                     sa.Column("id", sa.Integer(), nullable=False),
                     sa.Column("email", sa.String(), nullable=False),
                     sa.Column("passwort", sa.String(), nullable=False),
                     sa.Column("created_at", sa.TIMESTAMP(timezone=True),server_default=sa.text("now()"), nullable=False, ),
                     sa.PrimaryKeyConstraint("id"),
                     sa.UniqueConstraint("email")
                     
                     )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users")
    pass
