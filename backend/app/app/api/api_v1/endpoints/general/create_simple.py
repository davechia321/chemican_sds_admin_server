import os
import re
import shutil
import tempfile
import zipfile
from typing import Any

import openpyxl
from app import crud
from app.api import deps
from app.core.config import settings
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


def sanitize_filename(filename):
    # Windowsでファイル名として使用できない文字を置換
    return re.sub(r'[\\/*?:"<>|]', "", filename)


def remove_last_pdf_extension(s: str) -> str:
    if s.lower().endswith('.pdf'):
        return s[:-4]
    return s


def zip_files(directory, zip_filename):
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED, strict_timestamps=False) as zipf:
        for root, _, files in os.walk(directory):
            for file in files:
                if file != os.path.basename(zip_filename):
                    file_path = os.path.join(root, file)
                    encoded_file_name = file.encode('utf-8', 'ignore').decode('utf-8')
                    zipf.write(file_path, encoded_file_name)


def create_work_step_txt(temp_dir, sds, cas_count, cannot_create_count):
    content = (
        "対象SDSのうちCAS番号が記載されているもののみを出力します。\n\n"
        f"対象SDS {settings.ORIGIN_URL}/#/dashboard/sds/index?uuid={sds.uuid}&name={sds.name}\n"
        f"対象件数 {cas_count}件\n"
        f"非対象件数 {cannot_create_count}件\n\n"
        f"■ 操作方法\n"
        f"1. 「マクロを有効にする」をクリック\n"
        f"2. 「OK」をクリック\n"
        f"3. 「リスクアセスメントシート」でM12セル「CAS番号から入力」をクリック\n"
    )
    
    txt_file_path = os.path.join(temp_dir, "はじめに.txt")
    with open(txt_file_path, 'w', encoding='utf-8') as txt_file:
        txt_file.write(content)
    
    return txt_file_path


@router.get("/{sds_id}")
def get_create_simple_files(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        temp_dir = tempfile.mkdtemp(dir="/tmp")
        os.makedirs(temp_dir, exist_ok=True)
        
        sds = crud.sds.get_sds(db=db, uuid=sds_id, has_product=True, has_section3=True)

        if sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 自分以外の企業のデータを閲覧しようとしたらエラーを出す
        if current_user.company_id != sds.company_id:
            return JSONResponse(status_code=403, content="Not Authenticated",)

        cas_count = 0
        cannot_create_count = 0
        CAS_REGEX = r"^\d{1,7}-\d{2}-\d$"

        for product in sds.sds_products:
            for section3 in product.sds_section3.material_list:
                
                # CAS番号が一つもない場合はスキップ
                if all(not re.search(CAS_REGEX, cas.cas_number) for cas in section3.cas_list):
                    cannot_create_count += 1
                    continue

                for cas in section3.cas_list:

                    # CAS番号の形式をチェック -> エクセル出力
                    if re.match(CAS_REGEX, cas.cas_number):
                        name = sanitize_filename(remove_last_pdf_extension(sds.name))  # sds.nameをサニタイズします
                        output_file_name = f"{cas.cas_number}_{name}.xlsm"
                        output_file_path = os.path.join(temp_dir, output_file_name)

                        shutil.copy("create_simple.xlsm", output_file_path)

                        workbook = openpyxl.load_workbook(output_file_path, keep_vba=True)
                        sheet = workbook["リスクアセスメントシート"]
                        sheet["D10"] = product.name
                        sheet["D12"] = cas.cas_number
                        workbook.save(output_file_path)

                        cas_count += 1


        create_work_step_txt(temp_dir, sds, cas_count, cannot_create_count)

        zip_filename = f"CREATE SIMPLE.zip"
        zip_path = os.path.join(temp_dir, zip_filename)
        zip_files(temp_dir, zip_path)

        return FileResponse(zip_path, headers={"Content-Disposition": f"attachment; filename={zip_filename}"})

    except Exception as e:
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=500, detail=str(e))