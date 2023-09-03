"""add_unit_sds_section8

Revision ID: 0ac4de30fefc
Revises: f531a19fb999
Create Date: 2023-06-09 14:46:29.398187

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "0ac4de30fefc"
down_revision = "f531a19fb999"
branch_labels = None
depends_on = None


def upgrade():
    # SdsSection8ACGIH
    op.add_column(
        "sds_section8_acgih",
        sa.Column(
            "concentration", sa.Float(), nullable=True, server_default=None,
        ),
    )
    op.alter_column(
        "sds_section8_acgih",
        "ppm",
        new_column_name="concentration_note",
    )
    op.add_column(
        "sds_section8_acgih",
        sa.Column(
            "concentration_unit", sa.String(), nullable=False, server_default="",
        ),
    )
    op.add_column(
        "sds_section8_acgih",
        sa.Column("amount_unit", sa.String(), nullable=False, server_default="",),
    )
    op.alter_column(
        "sds_section8_acgih",
        "amount",
        new_column_name="amount_note",
    )
    op.add_column(
        "sds_section8_acgih",
        sa.Column("amount", sa.Float(), nullable=True, server_default=None,),
    )

    # SdsSection8JSOH
    op.add_column(
        "sds_section8_jsoh",
        sa.Column(
            "concentration", sa.Float(), nullable=True, server_default=None,
        ),
    )
    op.alter_column(
        "sds_section8_jsoh",
        "ppm",
        new_column_name="concentration_note",
    )
    op.add_column(
        "sds_section8_jsoh",
        sa.Column(
            "concentration_unit", sa.String(), nullable=False, server_default="",
        ),
    )
    op.add_column(
        "sds_section8_jsoh",
        sa.Column("amount_unit", sa.String(), nullable=False, server_default="",),
    )
    op.alter_column(
        "sds_section8_jsoh",
        "amount",
        new_column_name="amount_note",
    )
    op.add_column(
        "sds_section8_jsoh",
        sa.Column("amount", sa.Float(), nullable=True, server_default=None,),
    )

    # SdsSection8DNELDMEL
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column(
            "concentration", sa.Float(), nullable=True, server_default=None,
        ),
    )
    op.alter_column(
        "sds_section8_dnel_dmel",
        "ppm",
        new_column_name="concentration_note",
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column(
            "concentration_unit", sa.String(), nullable=False, server_default="",
        ),
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column("amount_unit", sa.String(), nullable=False, server_default="",),
    )
    op.alter_column(
        "sds_section8_dnel_dmel",
        "amount",
        new_column_name="amount_note",
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column("amount", sa.Float(), nullable=True, server_default=None,),
    )
    op.execute(
        "UPDATE sds_section8_acgih SET concentration_unit = 'ppm', amount_unit = 'mg/m3';"
    )
    op.execute(
        "UPDATE sds_section8_jsoh SET concentration_unit = 'ppm', amount_unit = 'mg/m3';"
    )
    op.execute(
        "UPDATE sds_section8_dnel_dmel SET concentration_unit = 'ppm', amount_unit = 'mg/m3';"
    )
    op.execute(
        """
        UPDATE sds_section8_acgih SET
        concentration = coalesce((SELECT array_agg(i) FROM (SELECT (regexp_matches(REGEXP_REPLACE(REVERSE(REGEXP_REPLACE(REVERSE(concentration_note), ',', '.')), ',', ''), '([0-9][0-9.]*)', 'g'))[1] i)t)[1]::double precision, NULL),
        amount = coalesce((SELECT array_agg(i) FROM (SELECT (regexp_matches(REGEXP_REPLACE(REVERSE(REGEXP_REPLACE(REVERSE(amount_note), ',', '.')), ',', ''), '([0-9][0-9.]*)', 'g'))[1] i)t)[1]::double precision, NULL);
        """
    )
    op.execute(
        """
        UPDATE sds_section8_jsoh SET
        concentration = coalesce((SELECT array_agg(i) FROM (SELECT (regexp_matches(REGEXP_REPLACE(REVERSE(REGEXP_REPLACE(REVERSE(concentration_note), ',', '.')), ',', ''), '([0-9][0-9.]*)', 'g'))[1] i)t)[1]::double precision, NULL),
        amount = coalesce((SELECT array_agg(i) FROM (SELECT (regexp_matches(REGEXP_REPLACE(REVERSE(REGEXP_REPLACE(REVERSE(amount_note), ',', '.')), ',', ''), '([0-9][0-9.]*)', 'g'))[1] i)t)[1]::double precision, NULL);
        """
    )
    op.execute(
        """
        UPDATE sds_section8_dnel_dmel SET
        concentration = coalesce((SELECT array_agg(i) FROM (SELECT (regexp_matches(REGEXP_REPLACE(REVERSE(REGEXP_REPLACE(REVERSE(concentration_note), ',', '.')), ',', ''), '([0-9][0-9.]*)', 'g'))[1] i)t)[1]::double precision, NULL),
        amount = coalesce((SELECT array_agg(i) FROM (SELECT (regexp_matches(REGEXP_REPLACE(REVERSE(REGEXP_REPLACE(REVERSE(amount_note), ',', '.')), ',', ''), '([0-9][0-9.]*)', 'g'))[1] i)t)[1]::double precision, NULL);
        """
    )

    pass


def downgrade():
    # SdsSection8ACGIH
    op.drop_column("sds_section8_acgih", "amount")
    op.alter_column("sds_section8_acgih", "amount_note", new_column_name="amount")
    op.drop_column("sds_section8_acgih", "amount_unit")
    op.drop_column("sds_section8_acgih", "concentration_unit")
    op.drop_column("sds_section8_acgih", "concentration")
    op.alter_column(
        "sds_section8_acgih",
        "concentration_note",
        new_column_name="ppm",
    )

    # SdsSection8JSOH
    op.drop_column("sds_section8_jsoh", "amount")
    op.alter_column("sds_section8_jsoh", "amount_note", new_column_name="amount")
    op.drop_column("sds_section8_jsoh", "amount_unit")
    op.drop_column("sds_section8_jsoh", "concentration_unit")
    op.drop_column("sds_section8_jsoh", "concentration")
    op.alter_column(
        "sds_section8_jsoh",
        "concentration_note",
        new_column_name="ppm",
    )

    # SdsSection8DNELDMEL
    op.drop_column("sds_section8_dnel_dmel", "amount")
    op.alter_column("sds_section8_dnel_dmel", "amount_note", new_column_name="amount")
    op.drop_column("sds_section8_dnel_dmel", "amount_unit")
    op.drop_column("sds_section8_dnel_dmel", "concentration_unit")
    op.drop_column("sds_section8_dnel_dmel", "concentration")
    op.alter_column(
        "sds_section8_dnel_dmel",
        "concentration_note",
        new_column_name="ppm",
    )
    pass
