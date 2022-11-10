"""add_company_name_column_sds_table

Revision ID: a0e1827b6209
Revises: a5308ae95dc2
Create Date: 2022-11-08 14:22:52.583840

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "a0e1827b6209"
down_revision = "a5308ae95dc2"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds",
        sa.Column(
            "company_name",
            sa.Text,
            nullable=False,
            server_default="",
        ),
    )
    op.create_index(op.f("idx_sds_company_name"), "sds", ["company_name"], unique=False)
    pass


def downgrade():
    op.drop_index(op.f("idx_sds_company_name"), table_name="sds")
    op.drop_column("sds", "company_name")
    pass
