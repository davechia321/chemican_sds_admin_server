"""create_sds_section_update_by_ai

Revision ID: 8efad2a4eb40
Revises: 63316df52e72
Create Date: 2024-01-17 12:18:09.577020

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision = '8efad2a4eb40'
down_revision = '63316df52e72'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section_updated_by_ai",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column(
            "sds_id",
            sa.String(),
            sa.ForeignKey("sds.uuid"),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section0",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_product",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section1",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section2_ghs",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section2_label",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section3",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section8",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section8_acgih",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section8_jsoh",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section8_dnel_dmel",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section9",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section14",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "is_updated_section15",
            sa.Boolean(),
            nullable=False,
            index=True,
        ),
        sa.Column(
            'created_at',
            postgresql.TIMESTAMP(),
            server_default=sa.text('CURRENT_TIMESTAMP'),
            nullable=False,
            comment='登録日時',
        ),
        sa.Column(
            'updated_at',
            postgresql.TIMESTAMP(),
            server_default=sa.text('CURRENT_TIMESTAMP'),
            nullable=False,
            comment='最終更新日時',
        ),
        sa.Column(
            'deleted_at',
            postgresql.TIMESTAMP(),
            nullable=True,
            comment='削除日時',
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.execute("""
INSERT INTO sds_section_updated_by_ai(
    sds_id,
    is_updated_section0,
    is_updated_product,
    is_updated_section1,
    is_updated_section2_ghs,
    is_updated_section2_label,
    is_updated_section3,
    is_updated_section8,
    is_updated_section8_acgih,
    is_updated_section8_jsoh,
    is_updated_section8_dnel_dmel,
    is_updated_section9,
    is_updated_section14,
    is_updated_section15
)
SELECT
    s.uuid,
    False,
    False,
    False,
    False,
    False,
    False,
    False,
    False,
    False,
    False,
    False,
    False,
    False
FROM sds AS s;
               """)


def downgrade():
    op.drop_table("sds_section_updated_by_ai")
