"""merge_file_tables_to_sds_table

Revision ID: c9b5db9749a1
Revises: ec3c2bd2cf18
Create Date: 2022-12-15 17:43:56.291245

"""
from app.constant.enum import StatusId


from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "c9b5db9749a1"
down_revision = "ec3c2bd2cf18"
branch_labels = None
depends_on = None


def upgrade():
    op.drop_index(op.f("idx_sds_product_name"), table_name="sds")
    op.drop_column("sds", "product_name")
    op.execute("CREATE SEQUENCE sds_id_seq AS integer;")
    op.execute(
        "alter table sds add column id integer NOT NULL DEFAULT nextval('sds_id_seq')"
    )
    op.add_column(
        "sds",
        sa.Column("name", sa.String(), nullable=False, server_default=""),
    )
    op.add_column(
        "sds",
        sa.Column("timestamp", sa.Integer(), nullable=False, server_default="0"),
    )
    op.add_column(
        "sds",
        sa.Column(
            "note",
            sa.Text,
            nullable=False,
            server_default="",
        ),
    )
    op.add_column(
        "sds",
        sa.Column(
            "status_id",
            sa.INTEGER,
            sa.ForeignKey("m_status.id"),
            server_default=f"{StatusId.DEFAULT}",
        ),
    )
    op.add_column(
        "sds",
        sa.Column(
            "updated_by",
            sa.String,
            sa.ForeignKey("user.uuid"),
        ),
    )
    op.add_column(
        "sds",
        sa.Column(
            "published_at",
            sa.Date(),
            nullable=True,
            server_default=None,
        ),
    )
    op.add_column(
        "sds",
        sa.Column(
            "revised_at",
            sa.Date(),
            nullable=True,
            server_default=None,
        ),
    )
    pass


def downgrade():
    op.drop_column("sds", "id")
    op.execute("DROP SEQUENCE sds_id_seq;")
    op.drop_column("sds", "name")
    op.drop_column("sds", "timestamp")
    op.drop_column("sds", "note")
    op.drop_column("sds", "status_id")
    op.drop_column("sds", "updated_by")
    op.drop_column("sds", "published_at")
    op.drop_column("sds", "revised_at")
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
