"""change expense amount to numeric

Revision ID: ec366c1b304a
Revises: 04bd560aa3bf
Create Date: 2026-12-25 23:08:58.968412

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ec366c1b304a'
down_revision: Union[str, Sequence[str], None] = '04bd560aa3bf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.alter_column(
    'expenses',
    'amount',
    existing_type=sa.DOUBLE_PRECISION(precision=53),
    type_=sa.Numeric(precision=10, scale=2),
    existing_nullable=False,
    postgresql_using='amount::numeric(10,2)'
)


def downgrade() -> None:
    """Downgrade schema."""

    op.alter_column(
    'expenses',
    'amount',
    existing_type=sa.Numeric(precision=10, scale=2),
    type_=sa.DOUBLE_PRECISION(precision=53),
    existing_nullable=False,
    postgresql_using='amount::double precision'
)
