"""create_m_section8_category

Revision ID: 4b7327de150b
Revises: 8bfea97cfbd2
Create Date: 2023-10-24 17:35:52.998690

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision = '4b7327de150b'
down_revision = '8bfea97cfbd2'
branch_labels = None
depends_on = None


def upgrade():
    m_sds_section8_category = op.create_table(
        "m_sds_section8_category",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("name", sa.String(), nullable=False, server_default=""),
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
        sa.PrimaryKeyConstraint("id"),
    )
    if m_sds_section8_category is None:
        return
    op.bulk_insert(
        m_sds_section8_category,
        [
            {
                "id": 0,
                "name": "-",
            },
            {
                "id": 100,
                "name": "TLV-TWA",
            },
            {
                "id": 101,
                "name": "TLV-STEL",
            },
            {
                "id": 102,
                "name": "C(Ceiling)",
            },
            {
                "id": 200,
                "name": "作業者 ; Worker",
            },
            {
                "id": 201,
                "name": "消費者 ; Consumer",
            },
            {
                "id": 202,
                "name": "その他 ; Other",
            },
            {
                "id": 300,
                "name": "Long-term",
            },
            {
                "id": 301,
                "name": 'Short-term',
            },
            {
                "id": 400,
                "name": '経皮 ; Dermal',
            },
            {
                "id": 401, 
                "name": '吸入 ; Inhalation',
            },
            {
                "id": 402, 
                "name": '経口 ; Oral',
            },
            {
                "id": 403, 
                "name": 'その他 ; Other',
            },
            {
                "id": 500,
                "name": 'Systemic',
            },
            {
                "id": 501,
                "name": 'Local',
            },
            {
                "id": 600,
                "name": '許容濃度 ; Allowable Concentration',
            },
            {
                "id": 601,
                "name": '最大許容濃度 ; Maximum Permissible Concentration ; Ceiling',
            },
            {
                "id": 700,
                "name": '第1種粉塵 ; Class1',
            },
            {
                "id": 701,
                "name": '第2種粉塵 ; Class2',
            },
            {
                "id": 702,
                "name": '第3種粉塵 ; Class3',
            },
            {
                "id": 800,
                "name": '吸入性粉じん ; Inhalant',
            },
            {
                "id": 801,
                "name": '総粉じん ; Total',
            },
            {
                "id": 802,
                "name": 'その他 ; Other',
            },
        ]
    )
    pass


def downgrade():
    op.drop_table("m_sds_section8_category")
    pass
