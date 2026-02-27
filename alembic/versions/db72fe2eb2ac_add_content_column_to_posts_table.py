"""add content column to posts table

Revision ID: db72fe2eb2ac
Revises: efe4a9da462c
Create Date: 2026-02-27 14:00:10.817217

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'db72fe2eb2ac'
down_revision: Union[str, Sequence[str], None] = 'efe4a9da462c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts",sa.Column("content",sa.String,nullable=False))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts","content")
