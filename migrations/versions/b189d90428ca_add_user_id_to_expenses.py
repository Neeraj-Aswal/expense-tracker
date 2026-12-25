"""add user id to expenses

Revision ID: b189d90428ca
Revises: 39e2e4605c51
Create Date: 2026-12-24 01:26:22.662176

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b189d90428ca'
down_revision: Union[str, Sequence[str], None] = '39e2e4605c51'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'expenses',
        sa.Column('user_id', sa.Integer(), nullable=True)
    )

    op.create_foreign_key(
        'fk_expenses_user_id_users',
        'expenses',
        'users',
        ['user_id'],
        ['id']
    )


def downgrade() -> None:
    op.drop_constraint(
        'fk_expenses_user_id_users',
        'expenses',
        type_='foreignkey'
    )

    op.drop_column('expenses', 'user_id')