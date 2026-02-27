"""add user table

Revision ID: 1bd8b1914f15
Revises: db72fe2eb2ac
Create Date: 2026-02-27 14:06:11.632258

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1bd8b1914f15'
down_revision: Union[str, Sequence[str], None] = 'db72fe2eb2ac'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("users",
    sa.Column("id",sa.Integer,primary_key=True,nullable=False),
    sa.Column("email",sa.String,nullable=False,unique=True),
    sa.Column("password",sa.String,nullable=False),
    sa.Column("created_at",sa.TIMESTAMP(timezone=True),nullable=False,server_default=sa.text('now()')),
    sa.PrimaryKeyConstraint("id"),
    sa.UniqueConstraint("email")
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users")
