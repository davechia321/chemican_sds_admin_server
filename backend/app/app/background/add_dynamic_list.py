from app import crud
from app.db.session import SessionLocal
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list import DynamicListCreate
from fastapi import BackgroundTasks, FastAPI
from fastapi.responses import JSONResponse

cloud_logger = CloudLogger()

def task_add_dynamic_list(company_id: str):
    db = SessionLocal()

    try:
        obj_in_ishl = DynamicListCreate(
            company_id=company_id,
            name="安衛法：ラベル表示・SDS交付の義務化対象物質（リスクアセスメント対象物質）を含む可能性のあるSDS",
            description="""リスト概要：　安衛法の表示通知対象物質（2026年（令和8年）4月1日追加予定分までを含む）を含む可能性のあるSDSのリスト

該当法令：　労働安全衛生法（安衛法）
対象規則：　ラベル表示・SDS交付義務対象物質（リスクアセスメント対象物質） 2026年（令和8年）4月1日追加予定分まで
抽出条件：　SDS3章（組成及び成分情報）に、ラベル表示・SDS交付義務対象物質に指定されている物質のCAS番号が記載されているSDSを抽出
注意事項：　CAS番号が指定されていないラベル表示・SDS交付義務対象物質は抽出しておりません。SDS3章（組成及び成分情報）にCAS番号が記載されていない場合は抽出しておりません。
出典：
労働安全衛生総合研究所（ https://www.jniosh.johas.go.jp/index.html ）
NITE-CHRIP （NITE 化学物質総合情報提供システム）（ https://www.nite.go.jp/chem/chrip/chrip_search/sltLst ）""",
            created_by="ケミカン運営",
            query="-")

        obj_in_svhc = DynamicListCreate(
            company_id=company_id,
            name="REACH規則 SVHC対象物質（第30次まで）を含む可能性のあるSDS",
            description="""リスト概要：　REACH規則 SVHC対象物質（2024年1月確定 第30次まで）を含む可能性のあるSDSのリスト

該当法令：　REACH規則
対象規則：　SVHC 2024年1月確定 第30次まで
抽出条件：　SDS3章（組成及び成分情報）に、SVHCに指定されている物質のCAS番号が記載されているSDSを抽出
注意事項：　CAS番号が指定されていないSVHC対象物質は抽出しておりません。SDS3章（組成及び成分情報）にCAS番号が記載されていない場合は抽出しておりません。
出典：　ECHA（ https://echa.europa.eu/home ）""",
            created_by="ケミカン運営",
            query="-",
        )

        obj_in_5years = DynamicListCreate(
            company_id=company_id,
            name="SDSの最終更新日・改訂日（作成日しか記載がない場合は作成日）から5年以上経過している可能性のあるSDS",
            description="""リスト概要：　SDSの最終更新日・改訂日（作成日しか記載がない場合は作成日）から5年以上経過している可能性のあるSDSのリスト
該当法令：　
対象規則：　
抽出条件：　最終更新日・改訂日（作成日しか記載がない場合は作成日）から現在の日付までの経過時間の差が5年以上となるSDSを抽出
注意事項：　
出典：　""",
            created_by="ケミカン運営",
            query="-",
        )

        dynamic_list_ishl = crud.dynamic_list.create(db=db, obj_in=obj_in_ishl)
        dynamic_list_svhc = crud.dynamic_list.create(db=db, obj_in=obj_in_svhc)
        dynamic_list_5years = crud.dynamic_list.create(db=db, obj_in=obj_in_5years)

        db.commit()

        return None

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)