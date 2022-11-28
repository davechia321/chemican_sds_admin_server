"""add_product_name_to_sds_table

Revision ID: 8a9bf9250f85
Revises: a0e1827b6209
Create Date: 2022-11-23 22:38:50.804655

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "8a9bf9250f85"
down_revision = "a0e1827b6209"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds",
        sa.Column(
            "product_name",
            sa.String,
            nullable=False,
            server_default="",
        ),
    )
    op.create_index(op.f("idx_sds_product_name"), "sds", ["product_name"], unique=False)
    pass


def downgrade():
    op.drop_index(op.f("idx_sds_product_name"), table_name="sds")
    op.drop_column("sds", "product_name")
    pass
