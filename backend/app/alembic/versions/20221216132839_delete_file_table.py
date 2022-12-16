"""delete_file_table

Revision ID: b74b9d3d9f44
Revises: c9b5db9749a1
Create Date: 2022-12-16 13:28:39.384669

"""
from datetime import datetime

from alembic import op
import sqlalchemy as sa

from app.constant.enum import StatusId

# revision identifiers, used by Alembic.
revision = "b74b9d3d9f44"
down_revision = "c9b5db9749a1"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "assistant_log",
        sa.Column(
            "sds_id",
            sa.String,
            sa.ForeignKey("sds.uuid"),
        ),
    )
    op.drop_column("sds", "file_id")
    op.drop_column("assistant_log", "file_id")
    op.drop_index(op.f("idx_file_uuid"), table_name="file")
    op.drop_index(op.f("idx_file_name"), table_name="file")
    op.drop_index(op.f("idx_file_company_id"), table_name="file")
    op.drop_table("file")
    op.execute("DROP SEQUENCE file_id_seq;")
    pass


def downgrade():
    op.create_table(
        "file",
        sa.Column("uuid", sa.String(45), nullable=False, default=""),
        sa.Column("name", sa.String(), nullable=False, default=""),
        sa.Column("timestamp", sa.Integer(), nullable=False, default=0),
        sa.Column(
            "note",
            sa.Text,
            nullable=False,
            server_default="",
        ),
        sa.Column(
            "country",
            sa.String(10),
            nullable=True,
            default=None,
        ),
        sa.Column(
            "status_id",
            sa.INTEGER,
            sa.ForeignKey("m_status.id"),
            server_default=f"{StatusId.DEFAULT}",
        ),
        sa.Column(
            "user_id",
            sa.String,
            sa.ForeignKey("user.uuid"),
        ),
        sa.Column("company_id", sa.String(45), nullable=False, default=""),
        sa.Column(
            "published_at",
            sa.Date(),
            nullable=True,
            default=None,
        ),
        sa.Column(
            "revised_at",
            sa.Date(),
            nullable=True,
            default=None,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            default=datetime.now(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            default=datetime.now(),
        ),
        sa.Column(
            "deleted_at",
            sa.DateTime(),
            nullable=True,
            server_default=None,
        ),
        sa.ForeignKeyConstraint(["company_id"], ["company.uuid"]),
        sa.ForeignKeyConstraint(["status_id"], ["m_status.id"]),
        sa.PrimaryKeyConstraint("uuid"),
    )
    op.create_index(op.f("idx_file_uuid"), "file", ["uuid"], unique=False)
    op.create_index(op.f("idx_file_name"), "file", ["name"], unique=False)
    op.create_index(
        op.f("idx_file_company_id"),
        "file",
        ["company_id"],
        unique=False,
    )
    op.execute("CREATE SEQUENCE file_id_seq AS integer;")
    op.execute(
        "alter table file add column id integer NOT NULL DEFAULT nextval('file_id_seq')"
    )
    op.add_column(
        "sds",
        sa.Column(
            "file_id",
            sa.String,
            sa.ForeignKey("file.uuid"),
        ),
    )
    op.add_column(
        "assistant_log",
        sa.Column(
            "file_id",
            sa.String,
            sa.ForeignKey("file.uuid"),
        ),
    )
    op.drop_column("assistant_log", "sds_id")
    pass
