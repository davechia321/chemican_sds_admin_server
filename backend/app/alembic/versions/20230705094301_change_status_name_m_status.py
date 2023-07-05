"""change_status_name_m_status

Revision ID: 0980be377617
Revises: 0ad3c07dc47e
Create Date: 2023-07-05 09:43:01.885719

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '0980be377617'
down_revision = '0ad3c07dc47e'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        UPDATE m_status SET name =
            CASE WHEN id = 10000 THEN 'アップロード中'
                 WHEN id = 20000 THEN '仕分け完了・1次チェック前'
                 WHEN id = 30000 THEN '1次チェック中'
                 WHEN id = 40000 THEN '1次チェック完了・2次チェック前'
                 WHEN id = 50000 THEN '2次チェック中'
                 WHEN id = 60000 THEN '2次チェック完了'
            ELSE name
            END;
;"""
    )
    pass


def downgrade():
    op.execute(
        """
        UPDATE m_status SET name =
            CASE WHEN id = 10000 THEN '処理中'
                 WHEN id = 20000 THEN '分析完了'
                 WHEN id = 30000 THEN '補正中'
                 WHEN id = 40000 THEN '作業完了'
                 WHEN id = 50000 THEN 'ダブルチェック中'
                 WHEN id = 60000 THEN 'ダブルチェック完了'
            ELSE name
            END;
;"""
    )
    pass
