"""create_company_plan_schedule_table

Revision ID: 0945c5107b0f
Revises: dd6e9caf5732
Create Date: 2024-04-30 21:48:32.311423

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision = '0945c5107b0f'
down_revision = 'dd6e9caf5732'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "company_plan_schedule",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column(
            "company_id",
            sa.String(),
            sa.ForeignKey("company.uuid"),
            nullable=False,
        ),
        sa.Column(
            "next_plan_id",
            sa.Integer(),
            sa.ForeignKey("m_plan.id"),
            nullable=False,
        ),
        sa.Column("scheduled_at", sa.DateTime(), nullable=False),
        sa.Column(
            "migrate_sds",
            sa.Boolean(),
            nullable=False,
            default=False,
            server_default="FALSE",
        ),
        sa.Column(
            "migrate_user",
            sa.Boolean(),
            nullable=False,
            default=False,
            server_default="FALSE",
        ),
        sa.Column("convert_company_uuids", sa.String()),
        sa.Column(
            "created_at",
            postgresql.TIMESTAMP(),
            nullable=False,
            default=sa.text("CURRENT_TIMESTAMP"),
            server_default=sa.text("CURRENT_TIMESTAMP"),
        ),
        sa.Column(
            "updated_at",
            postgresql.TIMESTAMP(),
            nullable=False,
            default=sa.text("CURRENT_TIMESTAMP"),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            onupdate=sa.text("CURRENT_TIMESTAMP"),
        ),
        sa.Column("deleted_at", postgresql.TIMESTAMP()),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        op.f("idx_company_plan_schedule_company_id"),
        "company_plan_schedule",
        ["company_id"],
        unique=False,
    )


def downgrade():
    op.drop_index(
        op.f("idx_company_plan_schedule_company_id"),
        table_name="company_plan_schedule",
    )
    op.drop_table("company_plan_schedule")
