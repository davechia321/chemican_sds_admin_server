"""change_regulation_name

Revision ID: 09ea4e79bb51
Revises: 8efad2a4eb40
Create Date: 2024-01-19 17:16:52.391455

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '09ea4e79bb51'
down_revision = '8efad2a4eb40'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("UPDATE m_regulation SET name = '貯蔵等の届出を要する物質（法第９条の３・危険物令第１条の１０） ; Article 9-3 Substances requiring notification of storage' WHERE id = 200040008;")  # noqa
    pass


def downgrade():
    op.execute("UPDATE m_regulation SET name = '貯蔵等の届出を要する物質（法第9条の3） ; Article 9-3 Substances requiring notification of storage' WHERE id = 200040008;")  # noqa
    pass
