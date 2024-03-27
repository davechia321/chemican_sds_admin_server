"""add department table

Revision ID: 4326b883bc71
Revises: 9d649d6d9022
Create Date: 2024-03-15 07:29:05.642225

"""
import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '4326b883bc71'
down_revision = '9d649d6d9022'
branch_labels = None
depends_on = None


def upgrade():
    # 部署テーブルを作成する
    op.create_table(
        'department',
        sa.Column('uuid', sa.String(), server_default=sa.text("gen_random_uuid()"), nullable=False),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('company_id', sa.String(), nullable=False),
        sa.Column('created_at', postgresql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False, comment='登録日時'),
        sa.Column('updated_at', postgresql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False, comment='最終更新日時'),
        sa.Column('deleted_at', postgresql.TIMESTAMP(), nullable=True, comment='削除日時'),
        sa.ForeignKeyConstraint(['company_id'], ['company.uuid'], ),
        sa.PrimaryKeyConstraint('uuid'),
        sa.UniqueConstraint("company_id", "name", "deleted_at"),
    )
    op.create_index(op.f('ix_department_name'), 'department', ['name'], unique=False)
    op.create_index(op.f('ix_department_uuid'), 'department', ['uuid'], unique=False)
    # 部署とユーザーの中間テーブルを作成する
    op.create_table(
        'department_user',
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column('department_id', sa.String(), nullable=False),
        sa.Column('user_id', sa.String(), nullable=False),
        sa.Column('created_at', postgresql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False, comment='登録日時'),
        sa.Column('updated_at', postgresql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False, comment='最終更新日時'),
        sa.ForeignKeyConstraint(['department_id'], ['department.uuid'], ),
        sa.ForeignKeyConstraint(['user_id'], ['user.uuid'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint("department_id", "user_id"),
    )
    op.create_index(op.f('ix_department_user_id'), 'department_user', ['id'], unique=False)
    # user テーブルの department に登録されている部署を department テーブルに登録する
    op.execute("""
    INSERT INTO department (name, company_id)
    SELECT DISTINCT u.department as name, u.company_id as company_id
    FROM "user" as u WHERE u.department != 'なし' AND u.department != '' AND u.department IS NOT NULL;
    """)
    # sds テーブルの created_department に登録されている部署を department テーブルに登録する
    op.execute("""
    INSERT INTO department (name, company_id)
    SELECT DISTINCT s.created_department as name, s.company_id as company_id
    FROM sds as s
    LEFT JOIN department as d ON s.created_department = d.name AND s.company_id = d.company_id
    WHERE s.created_department != 'なし'
      AND s.created_department != ''
      AND s.created_department IS NOT NULL
      AND d.name IS NULL;
    """)
    # user の所属部署を department_user テーブルに登録する
    op.execute("""
    INSERT INTO department_user (user_id, department_id)
    SELECT u.uuid as user_id, d.uuid as department_id
    FROM "user" as u LEFT JOIN department as d ON u.department = d.name AND u.company_id = d.company_id
    WHERE u.department != 'なし' AND u.department != '' AND u.department IS NOT NULL;
    """)

    # 部署と SDS の中間テーブルを作成する
    op.create_table(
        'sds_department',
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column('department_id', sa.String(), nullable=False),
        sa.Column('sds_id', sa.String(), nullable=False),
        sa.Column('created_at', postgresql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False, comment='登録日時'),
        sa.Column('updated_at', postgresql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False, comment='最終更新日時'),
        sa.ForeignKeyConstraint(['department_id'], ['department.uuid'], ),
        sa.ForeignKeyConstraint(['sds_id'], ['sds.uuid'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint("department_id", "sds_id"),
    )
    op.create_index(op.f('ix_sds_department_id'), 'sds_department', ['id'], unique=False)
    # sds の所属部署を sds_department テーブルに登録する
    op.execute("""
    INSERT INTO sds_department (sds_id, department_id)
    SELECT s.uuid as sds_id, d.uuid as department_id
    FROM sds as s LEFT JOIN department as d ON s.created_department = d.name AND s.company_id = d.company_id
    WHERE s.created_department != 'なし' AND s.created_department != '' AND s.created_department IS NOT NULL;
    """)

def downgrade():
    op.drop_index(op.f('ix_sds_department_id'), table_name='sds_department')
    op.drop_table('sds_department')
    op.drop_index(op.f('ix_department_user_id'), table_name='department_user')
    op.drop_table('department_user')
    op.drop_index(op.f('ix_department_uuid'), table_name='department')
    op.drop_index(op.f('ix_department_name'), table_name='department')
    op.drop_table('department')
