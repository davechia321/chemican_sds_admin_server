"""fix_checklist_svhc

Revision ID: 998358b87941
Revises: 658358b87941
Create Date: 2024-02-07 09:33:00.531151

"""
import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = '998358b87941'
down_revision = '658358b87941'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        UPDATE dynamic_list
        SET
            description = 'リスト概要：　REACH規則 SVHC対象物質（2024年1月確定 第30次まで）を含む可能性のあるSDSのリスト' || CHR (10) || CHR (10) || '該当法令：　REACH規則' || CHR (10) || '対象規則：　SVHC 2024年1月確定 第30次まで' || CHR (10) || '抽出条件：　SDS3章（組成及び成分情報）に、SVHCに指定されている物質のCAS番号が記載されているSDSを抽出' || CHR (10) || '注意事項：　CAS番号が指定されていないSVHC対象物質は抽出しておりません。SDS3章（組成及び成分情報）にCAS番号が記載されていない場合は抽出しておりません。' || CHR (10) || '出典：　ECHA（https://echa.europa.eu/home）'
        WHERE
            name = 'REACH規則 SVHC対象物質（第30次まで）を含む可能性のあるSDS';
        """  # noqa: E501
    )


def downgrade():
    pass