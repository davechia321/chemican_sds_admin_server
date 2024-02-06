"""change_m_sds_section2_ghs_cateory

Revision ID: 658358b87941
Revises: b6e149b88538
Create Date: 2024-01-30 18:33:00.531151

"""
import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = '658358b87941'
down_revision = 'b6e149b88538'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = 'REACH規則 SVHC対象物質（第30次まで）を含む可能性のあるSDS',
            description = 'リスト概要：　REACH規則 SVHC対象物質（2024年1月確定 第30次まで）を含む可能性のあるSDSのリスト' || CHR (10) || CHR (10) || '該当法令：　REACH規則' || CHR (10) || '対象規則：　SVHC 2024年1月確定 第30次まで' || CHR (10) || '抽出条件：　SDS3章（組成及び成分情報）に、SVHCに指定されている物質のCAS番号が記載されているSDSを抽出' || CHR (10) || '注意事項：　CAS番号が指定されていないSVHC対象物質は抽出しておりません。SDS3章（組成及び成分情報）にCAS番号が記載されていない場合は抽出しておりません。' || CHR (10) || '出典：　ECHA（https://echa.europa.eu/home）',
            query = '-'
        WHERE
            name = 'REACH規則 SVHC対象物質（第29次まで）を含む可能性のあるSDS';
        """  # noqa: E501
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = 'SDSの最終更新日・改訂日（作成日しか記載がない場合は作成日）から5年以上経過している可能性のあるSDS',
            description = 'リスト概要：　SDSの最終更新日・改訂日（作成日しか記載がない場合は作成日）から5年以上経過している可能性のあるSDSのリスト' || CHR (10) || '該当法令：　' || CHR (10) || '対象規則：　' || CHR (10) || '抽出条件：　最終更新日・改訂日（作成日しか記載がない場合は作成日）から現在の日付までの経過時間の差が5年以上となるSDSを抽出' || CHR (10) || '注意事項：　' || CHR (10) || '出典：　',
            query = '-'
        WHERE
            name = '最終更新日から5年以上経過している可能性のあるSDS';
        """
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = '安衛法：ラベル表示・SDS交付の義務化対象物質（リスクアセスメント対象物質）を含む可能性のあるSDS',
            description = 'リスト概要：　安衛法の表示通知対象物質（2026年（令和8年）4月1日追加予定分までを含む）を含む可能性のあるSDSのリスト' || CHR (10) || '該当法令：　労働安全衛生法（安衛法）' || CHR (10) || '対象規則：　ラベル表示・SDS交付義務対象物質（リスクアセスメント対象物質） 2026年（令和8年）4月1日追加予定分まで' || CHR (10) || '抽出条件：　SDS3章（組成及び成分情報）に、ラベル表示・SDS交付義務対象物質に指定されている物質のCAS番号が記載されているSDSを抽出' || CHR (10) || '注意事項：　CAS番号が指定されていないラベル表示・SDS交付義務対象物質は抽出しておりません。SDS3章（組成及び成分情報）にCAS番号が記載されていない場合は抽出しておりません。' || CHR (10) || '出典：' || CHR (10) || '労働安全衛生総合研究所（https://www.jniosh.johas.go.jp/index.html）' || CHR (10) || 'NITE-CHRIP （NITE 化学物質総合情報提供システム）（https://www.nite.go.jp/chem/chrip/chrip_search/sltLst）',
            query = '-'
        WHERE
            name = '安衛法に基づくラベル表示・SDS交付の義務化対象物質（リスクアセスメント対象物質）を含む可能性のあるSDS';
        """
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            description = 'リスト概要：　SDS3章（組成及び成分情報）に、化管法対象物質（令和4年分まで）のCAS番号又は物質名が含まれるSDS' || CHR (10) || '該当法令：　特定化学物質の環境への排出量の把握等及び管理の改善の促進に関する法律（化管法、PRTR）' || CHR (10) || '抽出条件：　以下の①②のいずれかに該当するSDSを抽出' || CHR (10) || '①　SDS3章（組成及び成分情報）に、化管法対象物質（令和4年分まで）に指定されている物質のCAS番号が記載されているSDS' || CHR (10) || '②　SDS3章（組成及び成分情報）に、化管法対象物質（令和4年分まで）に指定されている物質名が記載されているSDS' || CHR (10) || '注意事項：　CAS番号が指定されていない対象物質は抽出しておりません。SDS3章（組成及び成分情報）にCAS番号が記載されていない場合は抽出しておりません。SDS3章（組成及び成分情報）に、対象物質名に一部でも該当する物質があれば抽出しております。' || CHR (10) || '出典：　NITE CHRIP（https://www.nite.go.jp/chem/chrip/chrip_search/intSrhSpcLst?_e_trans=&slScNm=RJ_02_001）',
            query = '-'
        WHERE
            name = '化管法対象物質：令和４年度分までの排出量等の把握や令和４年度末までのSDS提供の対象';
        """
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            description = 'リスト概要：　SDS3章（組成及び成分情報）に、化管法対象物質（令和5年度以降分）のCAS番号又は物質名が含まれるSDS' || CHR (10) || '該当法令：　特定化学物質の環境への排出量の把握等及び管理の改善の促進に関する法律（化管法、PRTR）' || CHR (10) || '抽出条件：　以下の①②のいずれかに該当するSDSを抽出' || CHR (10) || '①　SDS3章（組成及び成分情報）に、化管法対象物質（令和5年度以降分）に指定されている物質のCAS番号が記載されているSDS' || CHR (10) || '②　SDS3章（組成及び成分情報）に、化管法対象物質（令和5年度以降分）に指定されている物質名が記載されているSDS' || CHR (10) || '注意事項：　CAS番号が指定されていない対象物質は抽出しておりません。SDS3章（組成及び成分情報）にCAS番号が記載されていない場合は抽出しておりません。SDS3章（組成及び成分情報）に、対象物質名に一部でも該当する物質があれば抽出しております。' || CHR (10) || '出典：　NITE CHRIP（https://www.nite.go.jp/chem/chrip/chrip_search/intSrhSpcLst?_e_trans=&slScNm=RJ_02_002）',
            query = '-'
        WHERE
            name = '化管法対象物質：令和５年度分以降の排出量等の把握や令和５年度以降のSDS提供の対象';
        """
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = '安衛法：「がん原性物質」及び「がん原性に係る指針対象物質に該当する物質」を含む可能性のあるSDS',
            description = 'リスト概要：　安衛法の「がん原性物質」及び「がん原性に係る指針対象物質に該当する物質」を含む可能性のあるSDS' || CHR (10) || '該当法令：　労働安全衛生法（安衛法）' || CHR (10) || '対象規則：　がん原性物質　及び　がん原性に係る指針対象物質' || CHR (10) || '抽出条件：' || CHR (10) || '①　SDS15章（適用法令）に、安衛法の「がん原性物質」及び「がん原性に係る指針対象物質」に該当すると考えられる内容の記載があるSDS' || CHR (10) || '②　SDS3章（組成及び成分情報）に、安衛法の「がん原性物」及び「がん原性に係る指針対象物質」に指定されている物質のCAS番号を含むSDS' || CHR (10) || '③　CASが指定されていない対象物質については、SDS3章（組成及び成分情報）に、対象物質名と完全に同じ物質名が記載されているSDS' || CHR (10) || '注意事項：　抽出条件②について、CAS番号が指定されていない対象物質は抽出しておりません。抽出条件③について、SDS3章（組成及び成分情報）に、対象物質名と一部だけ同じというものは抽出しておりません。' || CHR (10) || '出典：　NITE-CHRIP （NITE 化学物質総合情報提供システム）（https://www.nite.go.jp/chem/chrip/chrip_search/sltLst）',
            query = '-'
        WHERE
            name = 'がん原性物質';
        """
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = '毒物及び劇物取締法の規制対象物質を含む可能性のあるSDS',
            description = 'リスト概要：　毒物及び劇物取締法の規制対象物質を含む可能性のあるSDS' || CHR (10) || '該当法令：　毒物及び劇物取締法（毒劇法）' || CHR (10) || '抽出条件：以下の①②③のいずれかに該当するSDSを抽出' || CHR (10) || '①　SDS15章（適用法令）に、毒劇法に該当すると考えられる内容の記載があるSDS' || CHR (10) || '②　SDS3章（組成及び成分情報）に、毒劇法対象物質に指定されている物質のCAS番号が記載されているSDS' || CHR (10) || '③　SDS3章（組成及び成分情報）に、毒劇法対象物質に指定されている対象物質名と完全に同じ物質名が記載されているSDS' || CHR (10) || '注意事項：　抽出条件②について、CAS番号が指定されていない対象物質は抽出しておりません。抽出条件③について、SDS3章（組成及び成分情報）に、対象物質名と一部だけ同じというものは抽出しておりません。' || CHR (10) || '出典：　NITE-CHRIP（https://www.nite.go.jp/chem/chrip/chrip_search/sltLst）',
            query = '-'
        WHERE
            name = '毒物・劇物';
        """
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = '安衛法：強い変異原性が認められた化学物質を含む可能性のあるSDS',
            description = 'リスト概要：　安衛法の「強い変異原性が認められた化学物質」を含む可能性のあるSDS' || CHR (10) || '該当法令：　労働安全衛生法（安衛法）' || CHR (10) || '対象規則：　強い変異原性が認められた化学物質' || CHR (10) || '抽出条件：' || CHR (10) || '①　SDS15章（適用法令）に、安衛法の「強い変異原性が認められた化学物質」に該当すると考えられる内容の記載があるSDS' || CHR (10) || '②　SDS3章（組成及び成分情報）に、安衛法の「強い変異原性が認められた化学物質」に指定されている物質のCAS番号を含むSDS' || CHR (10) || '③　CASが指定されていない対象物質については、SDS3章（組成及び成分情報）に、対象物質名と完全に同じ物質名が記載されているSDS' || CHR (10) || '注意事項：　抽出条件②について、CAS番号が指定されていない対象物質は抽出しておりません。抽出条件③について、SDS3章（組成及び成分情報）に、対象物質名と一部だけ同じというものは抽出しておりません。' || CHR (10) || '出典：　NITE-CHRIP （NITE 化学物質総合情報提供システム）（https://www.nite.go.jp/chem/chrip/chrip_search/sltLst）',
            query = '-'
        WHERE
            name = '強い変異原性が認められた化学物質';
        """
    )


def downgrade():
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = 'REACH規則 SVHC対象物質（第29次まで）を含む可能性のあるSDS',
        WHERE
            name = 'REACH規則 SVHC対象物質（第30次まで）を含む可能性のあるSDS';
        """  # noqa: E501
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = '最終更新日から5年以上経過している可能性のあるSDS',
        WHERE
            name = 'SDSの最終更新日・改訂日（作成日しか記載がない場合は作成日）から5年以上経過している可能性のあるSDS';
        """
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = '安衛法に基づくラベル表示・SDS交付の義務化対象物質（リスクアセスメント対象物質）を含む可能性のあるSDS',
        WHERE
            name = '安衛法：ラベル表示・SDS交付の義務化対象物質（リスクアセスメント対象物質）を含む可能性のあるSDS';
        """
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = '安衛法：「がん原性物質」及び「がん原性に係る指針対象物質に該当する物質」を含む可能性のあるSDS'
        WHERE
            name = 'がん原性物質';
        """
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = '毒物及び劇物取締法の規制対象物質を含む可能性のあるSDS'
        WHERE
            name = '毒物・劇物';
        """
    )
    op.execute(
        """
        UPDATE dynamic_list
        SET
            name = '安衛法：強い変異原性が認められた化学物質を含む可能性のあるSDS'
        WHERE
            name = '強い変異原性が認められた化学物質';
        """
    )
