"""add_id_to_file_table

Revision ID: 899e5d9a9072
Revises: 44e8c4453690
Create Date: 2022-12-07 14:11:08.233828

"""
from alembic import op

# revision identifiers, used by Alembic.
revision = "899e5d9a9072"
down_revision = "44e8c4453690"
branch_labels = None
depends_on = None


def upgrade():
    op.execute("CREATE SEQUENCE file_id_seq AS integer;")
    op.execute(
        "alter table file add column id integer NOT NULL DEFAULT nextval('file_id_seq')"
    )
    pass


def downgrade():
    op.drop_column("file", "id")
    op.execute("DROP SEQUENCE file_id_seq;")
    pass
