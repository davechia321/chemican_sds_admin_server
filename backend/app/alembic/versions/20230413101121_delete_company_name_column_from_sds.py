"""delete_company_name_column_from_sds

Revision ID: b0c8fb524d7e
Revises: 2802e1ab3b38
Create Date: 2023-04-13 10:11:21.514915

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "b0c8fb524d7e"
down_revision = "2802e1ab3b38"
branch_labels = None
depends_on = None


def upgrade():
    op.drop_index(op.f("idx_sds_company_name"), table_name="sds")
    op.drop_column("sds", "company_name")
    pass


def downgrade():
    op.add_column(
        "sds", sa.Column("company_name", sa.Text, nullable=False, server_default="",),
    )
    op.create_index(op.f("idx_sds_company_name"), "sds", ["company_name"], unique=False)
    pass
