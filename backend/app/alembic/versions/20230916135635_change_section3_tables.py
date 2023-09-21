"""change_section3_tables

Revision ID: da4b68d4be4f
Revises: 0ac4de30fefc
Create Date: 2023-08-16 13:56:35.218034

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'da4b68d4be4f'
down_revision = '0ac4de30fefc'
branch_labels = None
depends_on = None


def upgrade():
    op.rename_table('sds_section3', 'sds_section3_material')
    op.execute(
        """
        ALTER INDEX sds_section3_pkey RENAME TO sds_section3_material_pkey;
        ALTER INDEX idx_sds_section3_created_at RENAME TO idx_sds_section3_material_created_at;
        ALTER INDEX idx_sds_section3_material_name RENAME TO idx_sds_section3_material_material_name;
        ALTER INDEX idx_sds_section3_sds_id RENAME TO idx_sds_section3_material_sds_id;
        ALTER INDEX idx_sds_section3_sds_product_id RENAME TO idx_sds_section3_material_sds_product_id;
        """
    )
    op.execute(
        """
        ALTER TRIGGER trigger_sds_section3_updated_at
        ON sds_section3_material RENAME
        TO trigger_sds_section3_material_updated_at;
        """
    )

    op.create_table(
        "sds_section3",
        sa.Column(
            "id",
            sa.Integer(),
            autoincrement=True,
            nullable=False,
            primary_key=True,
        ),
        sa.Column(
            "sds_id",
            sa.String(),
            sa.ForeignKey("sds.uuid"),
            nullable=True,
            index=True,
        ),
        sa.Column(
            "sds_product_id",
            sa.Integer(),
            sa.ForeignKey("sds_product.id"),
            nullable=True,
            unique=True,
            index=True,
        ),
        sa.Column("composition", sa.String(), server_default="", nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
            index=True
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column("deleted_at", sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(
            ["sds_id"],
            ["sds.uuid"],
        ),
        sa.ForeignKeyConstraint(
            ["sds_product_id"],
            ["sds_product.id"],
        ),
    )
    op.execute(
        """
        CREATE TRIGGER trigger_sds_section3_updated_at BEFORE UPDATE
        ON sds_section3 FOR EACH ROW EXECUTE PROCEDURE set_updated_at();
        """
    )
    op.execute(
        "INSERT INTO sds_section3 (sds_id, sds_product_id, composition) SELECT sds_id, id, 'なし ; None' FROM sds_product;"
    )

    op.add_column(
        "sds_section3_material",
        sa.Column(
            "sds_section3_id",
            sa.Integer(),
            sa.ForeignKey("sds_section3.id"),
            nullable=True,
            server_default=None,
            index=True,
        ),
    )
    op.execute(
        """
        UPDATE sds_section3_material
        SET sds_section3_id = sds_section3.id
        FROM sds_section3
        WHERE sds_section3_material.sds_product_id = sds_section3.sds_product_id;
        """
    )
    op.execute(
        """
        ALTER SEQUENCE sds_section3_id_seq RENAME TO sds_section3_material_id_seq;
        ALTER SEQUENCE sds_section3_id_seq1 RENAME TO sds_section3_id_seq;
        """
    )
    op.alter_column(
        "sds_section3_cas",
        "sds_section3_id",
        new_column_name="sds_section3_material_id",
    )
    op.drop_column("sds_section3_material", "sds_product_id")
    pass


def downgrade():
    op.add_column(
        "sds_section3_material",
        sa.Column(
            "sds_product_id",
            sa.Integer(),
            sa.ForeignKey("sds_product.id"),
            nullable=True,
            server_default=None,
            index=True
        ),
    )
    op.execute(
        """
        UPDATE sds_section3_material
        SET sds_product_id = sds_section3.sds_product_id
        FROM sds_section3
        WHERE sds_section3_material.sds_section3_id = sds_section3.id;
        """
    )
    op.drop_column("sds_section3_material", "sds_section3_id")
    op.drop_table("sds_section3")

    op.execute(
        """
        ALTER TRIGGER trigger_sds_section3_material_updated_at
        ON sds_section3_material
        RENAME TO trigger_sds_section3_updated_at;
        """
    )
    op.rename_table('sds_section3_material', 'sds_section3')
    op.execute(
        """
        ALTER INDEX sds_section3_material_pkey RENAME TO sds_section3_pkey;
        ALTER INDEX idx_sds_section3_material_created_at RENAME TO idx_sds_section3_created_at;
        ALTER INDEX idx_sds_section3_material_material_name RENAME TO idx_sds_section3_material_name;
        ALTER INDEX idx_sds_section3_material_sds_id RENAME TO idx_sds_section3_sds_id;
        ALTER INDEX ix_sds_section3_material_sds_product_id RENAME TO idx_sds_section3_sds_product_id;
        """
    )
    op.execute(
        """
        ALTER SEQUENCE sds_section3_material_id_seq RENAME TO sds_section3_id_seq;
        """
    )
    op.alter_column(
        "sds_section3_cas",
        "sds_section3_material_id",
        new_column_name="sds_section3_id",
    )
    pass
