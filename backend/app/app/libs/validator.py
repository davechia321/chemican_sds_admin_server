import pandas as pd
import pandera as pa
import datetime
import math
import re

from app.constant.constant import (
    COLUMN_SECTION8_ACGIH,
    COLUMN_SECTION8_JSOH,
    COLUMN_SECTION8_DNEL_DMEL,
    COLUMN_SECTION8_SKIN_PROTECTION,
)


def is_date(date_str):
    """
    「日付として解釈が可能であること」を確認する関数。
    """
    date_format = "%Y-%m-%d"
    try:
        # 空欄にはnanが自動的に入る
        if pd.isna(date_str):
            return True
        else:
            return bool(datetime.datetime.strptime(date_str, date_format))
    except ValueError:
        return False


def is_phone_number(phone_number):
    """
    電話番号のフォーマットが半角数字とハイフンであることを確認する関数。
    """
    try:
        # 空欄にはnanが自動的に入る
        if pd.isna(phone_number):
            return True
        else:
            return bool(re.match(r"^[0-9\-]+$", phone_number))
    except ValueError:
        return False


def drop_no_id_rows(df):
    """
    idが連番の数字であることを確認する関数。
    """
    drop_row_index = []
    for idx, id in enumerate(list(df["id"])):
        try:
            # indexとidの差が１かどうかで見分ける
            if int(id) - idx != 1:
                drop_row_index.append(idx)
        except ValueError:
            # そもそもidが空など数字出ない場合は例外となる
            drop_row_index.append(idx)
    return df.drop(drop_row_index)


def is_alphabets_and_numbers(text):
    """
    半角英数字とハイフンのみであることを確認する関数。
    """
    try:
        # 空欄にはnanが自動的に入る
        if pd.isna(text):
            return True
        else:
            return bool(re.match(r"^[0-9a-zA-Z\-]+$", str(text)))
    except ValueError:
        return False


def error_to_dict(err):
    sorted_errors = {}
    for row in err.failure_cases.itertuples():
        # どの値がエラーを出したか
        error_dict = {
            "value": ""
            if math.isnan(getattr(row, "failure_case"))
            else getattr(row, "failure_case")
        }
        # checkの値でエラーメッセージの出し分け
        if getattr(row, "check") == "not_nullable":
            error_message = "値が空です"
        # 自前バリデーション
        elif getattr(row, "check") == "<lambda>":
            error_message = "フォーマットが間違っています"
        #  選択肢にあるものを選んでいるか
        elif re.match("isin.+", getattr(row, "check")):
            error_message = f'{getattr(row, "column")}には{getattr(row, "check").lstrip("isin")}のいずれかを選択してください'
        else:
            error_message = getattr(row, "check")
        error_dict["error_message"] = error_message
        # index=Noneの場合
        if getattr(row, "index") is None:
            if 0 not in sorted_errors:
                sorted_errors[0] = {getattr(row, "column"): error_dict}
            else:
                sorted_errors[0][getattr(row, "column")] = error_dict
        # indexごとにエラーをまとめる
        else:
            if getattr(row, "index") + 1 not in sorted_errors:
                sorted_errors[getattr(row, "index") + 1] = {
                    getattr(row, "column"): error_dict
                }
            else:
                sorted_errors[getattr(row, "index") + 1][
                    getattr(row, "column")
                ] = error_dict
    # indexでエラーをソートする
    sorted_errors = dict(sorted(sorted_errors.items()))
    return sorted_errors


def filename_date_validation(file_path):
    sheet_name = "日時 - ファイル名"
    skiprows = 2
    usecols = ["file_name", "issue_date", "updated_date"]
    nrows = 1
    # dtype='str'で型指定
    df = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=usecols,
        nrows=nrows,
        engine="openpyxl",
        dtype="str",
    )
    error_msg = "日付は%Y-%m-%d形式で入力してください"
    # バリデーション
    filename_and_date_schema = pa.DataFrameSchema(
        {
            "file_name": pa.Column(nullable=False),
            "issue_date": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_date(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "updated_date": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_date(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
        },
        strict=True,
    )
    try:
        result_df = filename_and_date_schema.validate(df, lazy=True)
        return {"filename_and_date": {}}
    except pa.errors.SchemaErrors as err:
        return {"filename_and_date": error_to_dict(err)}


def get_cells_from_section1_by_column_name(column_name, filepath):
    sheet_name = "第1章 - Section 1"
    skiprows = 2
    usecols = [
        "id",
        "product_name",
    ]
    # dtype='str'で型指定
    df = pd.read_excel(
        filepath,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=usecols,
        engine="openpyxl",
        dtype="str",
    )
    # idが連番になっていない行を削除
    df = drop_no_id_rows(df)
    # 空白のみ削除
    return list(filter(None, list(df[column_name].dropna())))


def section1_validation(file_path):
    sheet_name = "第1章 - Section 1"
    skiprows = 2
    usecols = [
        "id",
        "product_name",
        "manufacturer_name",
        "manufacturer_address",
        "manufacturer_phone_number_1",
        "manufacturer_phone_number_2",
        "manufacturer_phone_number_3",
        "manufacturer_phone_number_4",
        "manufacturer_phone_number_5",
        "supplier_name",
        "supplier_address",
        "supplier_phone_number_1",
        "supplier_phone_number_2",
        "supplier_phone_number_3",
        "supplier_phone_number_4",
        "supplier_phone_number_5",
    ]
    # dtype='str'で型指定
    df = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=usecols,
        engine="openpyxl",
        dtype="str",
    )
    # idが連番になっていない行を削除
    df = drop_no_id_rows(df)
    nrows = len(df.index)
    error_msg = "電話番号は半角数字とハイフンのみで入力してください"
    # バリデーション
    section3_schema = pa.DataFrameSchema(
        {
            "id": pa.Column(nullable=False),
            "product_name": pa.Column(nullable=False),
            "manufacturer_name": pa.Column(nullable=False),
            "manufacturer_address": pa.Column(nullable=False),
            "manufacturer_phone_number_1": pa.Column(
                nullable=False,
                checks=[
                    pa.Check(
                        lambda g: is_phone_number(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "manufacturer_phone_number_2": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_phone_number(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "manufacturer_phone_number_3": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_phone_number(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "manufacturer_phone_number_4": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_phone_number(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "manufacturer_phone_number_5": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_phone_number(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "supplier_name": pa.Column(nullable=True),
            "supplier_address": pa.Column(nullable=True),
            "supplier_phone_number_1": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_phone_number(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "supplier_phone_number_2": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_phone_number(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "supplier_phone_number_3": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_phone_number(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "supplier_phone_number_4": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_phone_number(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "supplier_phone_number_5": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_phone_number(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
        },
        strict=True,
    )
    try:
        result_df = section3_schema.validate(df, lazy=True)
        return {"section_1": {}}
    except pa.errors.SchemaErrors as err:
        return {"section_1": error_to_dict(err)}


def section2_validation(file_path):
    sheet_name = "第2章 - Section 2"
    skiprows = 2
    # GHS labels
    ghs_label_cols = [
        "bomb",
        "fire",
        "fireCircle",
        "gas",
        "toxic",
        "corrosion",
        "exclamation",
        "health",
        "environment",
    ]
    ghs_labels = ["なし", "ラベルあり"]
    # Hazards
    hazard_cols = [
        # 物理化学的危険性 / Physical and Chemical Hazards
        "explosives",
        "flammableGases",
        "aerosols",
        "oxidizingGases",
        "gasesUnderPressure",
        "flammableLiquids",
        "flammableSolids",
        "selfReactive",
        "pyrophoricLiquids",
        "pyrophoricSolids",
        "selfHeating",
        "substancesAndMixtures",
        "oxidizingLiquids",
        "oxidizingSolids",
        "organicPeroxides",
        "corrosiveToMetals",
        "desensitizedExplosives",
        # 健康に対する有害性 / Health Hazards
        "acuteToxicityOral",
        "acuteToxicityDermal",
        "acuteToxicityInhalationGases",
        "acuteToxicityInhalationVapours",
        "acuteToxicityInhalationDusts",
        "acuteToxicityInhalationMists",
        "skinCorrosionIrritation",
        "seriousEyeDamageIrritation",
        "respiratorySensitization",
        "skinSensitization",
        "germCellMutagenicity",
        "carcinogenicity",
        "reproductiveToxicity",
        "reproductiveToxicity_hazard1",
        "reproductiveToxicity_hazard2",
        "reproductiveToxicity_hazard3",
        "reproductiveToxicity_hazard4",
        "reproductiveToxicity_hazard5",
        "reproductiveToxicity_hazard6",
        "reproductiveToxicity_hazard7",
        "reproductiveToxicity_hazard8",
        "reproductiveToxicity_hazard9",
        # "reproductiveToxicity_hazard10",自由記述なのでバリデーションがいらない
        "specificTargetOrganToxicitySingleExposure",
        "specificTargetOrganToxicitySingleExposure_hazard1",
        "specificTargetOrganToxicitySingleExposure_hazard2",
        "specificTargetOrganToxicitySingleExposure_hazard3",
        "specificTargetOrganToxicitySingleExposure_hazard4",
        "specificTargetOrganToxicitySingleExposure_hazard5",
        "specificTargetOrganToxicitySingleExposure_hazard6",
        "specificTargetOrganToxicitySingleExposure_hazard7",
        "specificTargetOrganToxicitySingleExposure_hazard8",
        "specificTargetOrganToxicitySingleExposure_hazard9",
        # "specificTargetOrganToxicitySingleExposure_hazard10", 自由記述なのでバリデーションがいらない
        "specificTargetOrganToxicityRepeatedExposure",
        "specificTargetOrganToxicityRepeatedExposure_hazard1",
        "specificTargetOrganToxicityRepeatedExposure_hazard2",
        "specificTargetOrganToxicityRepeatedExposure_hazard3",
        "specificTargetOrganToxicityRepeatedExposure_hazard4",
        "specificTargetOrganToxicityRepeatedExposure_hazard5",
        "specificTargetOrganToxicityRepeatedExposure_hazard6",
        "specificTargetOrganToxicityRepeatedExposure_hazard7",
        "specificTargetOrganToxicityRepeatedExposure_hazard8",
        "specificTargetOrganToxicityRepeatedExposure_hazard9",
        # "specificTargetOrganToxicityRepeatedExposure_hazard10", 自由記述なのでバリデーションがいらない
        "aspirationHazard",
        # 環境に対する有害性 / Environmental Hazards
        "hazardousToTheAquaticEnvironmentAcute",
        "hazardousToTheAquaticEnvironmentLongTerm",
        "hazardousToTheOzoneLayer",
    ]
    # explosives_categories
    explosives_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "不安定爆発物 ; Unstable Explosive",
        "等級 1.1 ; Division 1.1",
        "等級 1.2 ; Division 1.2",
        "等級 1.3 ; Division 1.3",
        "等級 1.4 ; Division 1.4",
        "等級 1.5 ; Division 1.5",
        "等級 1.6 ; Division 1.6",
    ]
    # flammableGases_categories
    flammableGases_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
    ]
    # aerosols_categories
    aerosols_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
    ]
    # oxidizingGases_categories
    oxidizingGases_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
    ]
    # gasesUnderPressure_categories
    gasesUnderPressure_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "圧縮ガス ; Compressed gas",
        "液化ガス ; Liquefied gas",
        "深冷液化ガス ; Refrigerated liquefied gas",
        "溶解ガス ; Dissolved gas",
    ]
    # flammableLiquids_categories
    flammableLiquids_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
        "区分3 ; Category3",
        "区分4 ; Category4",
    ]
    # flammableSolids_categories
    flammableSolids_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
    ]
    # selfReactive_categories
    selfReactive_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "タイプ A ; TypeA",
        "タイプ B ; TypeB",
        "タイプ C ; TypeC",
        "タイプ D ; TypeD",
        "タイプ E ; TypeE",
        "タイプ F ; TypeF",
        "タイプ G ; TypeG",
    ]
    # pyrophoricLiquids_categories
    pyrophoricLiquids_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
    ]
    # pyrophoricLiquids_categories
    pyrophoricLiquids_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
    ]
    # pyrophoricSolids_categories
    pyrophoricSolids_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
    ]
    # selfHeating_categories
    selfHeating_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
    ]
    # selfHeating_categories
    selfHeating_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
    ]
    # substancesAndMixtures_categories
    substancesAndMixtures_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
        "区分3 ; Category3",
    ]
    # oxidizingLiquids_categories
    oxidizingLiquids_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
        "区分3 ; Category3",
    ]
    # oxidizingSolids_categories
    oxidizingSolids_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
        "区分3 ; Category3",
    ]
    # organicPeroxides_categories
    organicPeroxides_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "タイプ A ; TypeA",
        "タイプ B ; TypeB",
        "タイプ C ; TypeC",
        "タイプ D ; TypeD",
        "タイプ E ; TypeE",
        "タイプ F ; TypeF",
        "タイプ G ; TypeG",
    ]
    # corrosiveToMetals_categories
    corrosiveToMetals_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
    ]
    # desensitizedExplosives_categories
    desensitizedExplosives_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
        "区分3 ; Category3",
        "区分4 ; Category4",
    ]
    # acuteToxicity_categories
    acuteToxicity_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
        "区分3 ; Category3",
        "区分4 ; Category4",
        "区分5 ; Category5",
    ]
    # skinCorrosionIrritation_categories
    skinCorrosionIrritation_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分1A ; Category1A",
        "区分1B ; Category1B",
        "区分1C ; Category1C",
        "区分2 ; Category2",
        "区分3 ; Category3",
    ]
    # seriousEyeDamageIrritation_categories
    seriousEyeDamageIrritation_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
        "区分2A ; Category2A",
        "区分2B ; Category2B",
    ]
    # respiratorySensitization_categories
    respiratorySensitization_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分1A ; Category1A",
        "区分1B ; Category1B",
    ]
    # skinSensitization_categories
    skinSensitization_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
    ]
    # germCellMutagenicity_categories
    germCellMutagenicity_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分1A ; Category1A",
        "区分1B ; Category1B",
        "区分2 ; Category2",
    ]
    # carcinogenicity_categories
    carcinogenicity_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分1A ; Category1A",
        "区分1B ; Category1B",
        "区分2 ; Category2",
    ]
    # reproductiveToxicity_categories
    reproductiveToxicity_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分1A ; Category1A",
        "区分1B ; Category1B",
        "区分2 ; Category2",
    ]
    # reproductiveToxicity_hazards
    reproductiveToxicity_hazards = [
        "授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation",
        "授乳影響 ; Lactation Effects",
        "奇形 ; Malformations",
        "体重減少 ; Weight Loss",
        "水頭症 ; Hydrocephalus",
        "骨化遅延 ; Ossification Delay",
        "発生への影響 ; Developmental Effects",
    ]
    # specificTargetOrganToxicityExposure_categories
    specificTargetOrganToxicityExposure_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
        "区分3 ; Category3",
    ]
    # specificTargetOrganToxicityExposure_hazards
    specificTargetOrganToxicityExposure_hazards = [
        "呼吸器 ; Respiratory Tract",
        "呼吸器系 ; Respiratory System",
        "肺 ; Lung",
        "気道刺激性 ; Respiratory Tract Irritation",
        "神経系 ; Nervous System",
        "中枢神経系 ; Central Nervous System",
        "末梢神経系 ; Peripheral Nervous System",
        "腎臓 ; Kidney",
        "全身毒性 ; Systemic Toxicity",
        "肝臓 ; Liver",
        "血液 ; Blood",
        "気管支 ; Bronchial",
        "血液系 ; Blood System",
        "副腎 ; Adrenal Gland",
        "聴覚器 ; Auditory System",
        "自律神経系 ; Autonomic Nervous System",
        "血液凝固系 ; Blood Coagulation System",
        "造血系 ; Hematopoietic System",
        "心血管系 ; Cardiovascular System",
        "血管系 ; Vascular System",
        "骨 ; Bone",
        "脳 ; Brain",
        "じん肺 ; Pneumoconiosis",
        "麻酔性 ; Anesthetic Properties",
        "麻酔作用 ; Anesthetic Effects",
        "麻酔効果 ; Anesthetic Effect",
        "骨化遅延 ; Ossification Delay",
        "脾臓 ; Spleen",
    ]
    # aspirationHazard_categories
    aspirationHazard_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
    ]
    # hazardousToTheAquaticEnvironmentAcute_categories
    hazardousToTheAquaticEnvironmentAcute_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
        "区分3 ; Category3",
    ]
    # hazardousToTheAquaticEnvironmentLongTerm_categories
    hazardousToTheAquaticEnvironmentLongTerm_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
        "区分2 ; Category2",
        "区分3 ; Category3",
        "区分4 ; Category4",
    ]
    # hazardousToTheOzoneLayer_categories
    hazardousToTheOzoneLayer_categories = [
        "区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)",
        "区分1 ; Category1",
    ]
    """
    GHSラベルのバリデーション
    """
    nrows = 1
    # dtype='str'で型指定
    df = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=ghs_label_cols,
        nrows=nrows,
        engine="openpyxl",
        dtype="str",
    )
    # バリデーション
    section2_schema = pa.DataFrameSchema(
        {
            # GHSラベル / GHS label
            "bomb": pa.Column(nullable=False, checks=pa.Check.isin(ghs_labels)),
            "fire": pa.Column(nullable=True, checks=pa.Check.isin(ghs_labels)),
            "fireCircle": pa.Column(nullable=True, checks=pa.Check.isin(ghs_labels)),
            "gas": pa.Column(nullable=True, checks=pa.Check.isin(ghs_labels)),
            "toxic": pa.Column(nullable=True, checks=pa.Check.isin(ghs_labels)),
            "corrosion": pa.Column(nullable=True, checks=pa.Check.isin(ghs_labels)),
            "exclamation": pa.Column(nullable=True, checks=pa.Check.isin(ghs_labels)),
            "health": pa.Column(nullable=True, checks=pa.Check.isin(ghs_labels)),
            "environment": pa.Column(nullable=True, checks=pa.Check.isin(ghs_labels)),
        },
        strict=True,
    )
    section2_error = {"section_2": {}}
    try:
        result_df = section2_schema.validate(df, lazy=True)
    except pa.errors.SchemaErrors as err:
        section2_error["section_2"] = error_to_dict(err)
    """
    Hazards区分のバリデーション（element_wise=False）
    """
    nrows = 5
    # dtype='str'で型指定
    df = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=hazard_cols,
        nrows=nrows,
        engine="openpyxl",
        dtype="str",
    )
    error_msg = "自由記述欄か選択肢のどちらかを入力してください。"
    # バリデーション
    section2_schema = pa.DataFrameSchema(
        {
            # 物理化学的危険性 / Physical and Chemical Hazards
            "explosives": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "flammableGases": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "aerosols": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "oxidizingGases": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "gasesUnderPressure": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "flammableLiquids": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "flammableSolids": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "selfReactive": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "pyrophoricLiquids": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "pyrophoricSolids": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "selfHeating": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "substancesAndMixtures": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "oxidizingLiquids": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "oxidizingSolids": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "organicPeroxides": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "corrosiveToMetals": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "desensitizedExplosives": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            # 健康に対する有害性 / Health Hazards
            # acuteToxicityの区分はすべて同じ
            "acuteToxicityOral": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "acuteToxicityDermal": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "acuteToxicityInhalationGases": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "acuteToxicityInhalationVapours": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "acuteToxicityInhalationDusts": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "acuteToxicityInhalationMists": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "skinCorrosionIrritation": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "seriousEyeDamageIrritation": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "respiratorySensitization": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "skinSensitization": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "germCellMutagenicity": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "carcinogenicity": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "reproductiveToxicity": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            # reproductiveToxicity_hazardは任意
            "reproductiveToxicity_hazard1": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "reproductiveToxicity_hazard2": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "reproductiveToxicity_hazard3": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "reproductiveToxicity_hazard4": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "reproductiveToxicity_hazard5": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "reproductiveToxicity_hazard6": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "reproductiveToxicity_hazard7": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "reproductiveToxicity_hazard8": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "reproductiveToxicity_hazard9": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "specificTargetOrganToxicitySingleExposure": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            # specificTargetOrganToxicitySingleExposure_hazardは任意
            "specificTargetOrganToxicitySingleExposure_hazard1": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicitySingleExposure_hazard2": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicitySingleExposure_hazard3": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicitySingleExposure_hazard4": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicitySingleExposure_hazard5": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicitySingleExposure_hazard6": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicitySingleExposure_hazard7": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicitySingleExposure_hazard8": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicitySingleExposure_hazard9": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicityRepeatedExposure": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            # specificTargetOrganToxicityRepeatedExposure_hazardは任意
            "specificTargetOrganToxicityRepeatedExposure_hazard1": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard2": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard3": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard4": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard5": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard6": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard7": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard8": pa.Column(
                nullable=True
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard9": pa.Column(
                nullable=True
            ),
            "aspirationHazard": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            # 環境に対する有害 / Environmental Hazards
            "hazardousToTheAquaticEnvironmentAcute": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "hazardousToTheAquaticEnvironmentLongTerm": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
            "hazardousToTheOzoneLayer": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(lambda g: is_properly_filled(g) == True, error=error_msg)
                ],
            ),
        },
        strict=True,
    )
    try:
        result_df = section2_schema.validate(df, lazy=True)
    except pa.errors.SchemaErrors as err:
        section2_error["section_2"] = error_merge(
            error_to_dict(err), section2_error["section_2"]
        )
        return section2_error
    """
    Hazards区分のバリデーション（element_wise=True）
    """
    nrows = 4
    # dtype='str'で型指定
    df = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=hazard_cols,
        nrows=nrows,
        engine="openpyxl",
        dtype="str",
    )
    # バリデーション
    section2_schema = pa.DataFrameSchema(
        {
            # 物理化学的危険性 / Physical and Chemical Hazards
            "explosives": pa.Column(
                nullable=True, checks=pa.Check.isin(explosives_categories)
            ),
            "flammableGases": pa.Column(
                nullable=True, checks=pa.Check.isin(flammableGases_categories)
            ),
            "aerosols": pa.Column(
                nullable=True, checks=pa.Check.isin(aerosols_categories)
            ),
            "oxidizingGases": pa.Column(
                nullable=True, checks=pa.Check.isin(oxidizingGases_categories)
            ),
            "gasesUnderPressure": pa.Column(
                nullable=True, checks=pa.Check.isin(gasesUnderPressure_categories)
            ),
            "flammableLiquids": pa.Column(
                nullable=True, checks=pa.Check.isin(flammableLiquids_categories)
            ),
            "flammableSolids": pa.Column(
                nullable=True, checks=pa.Check.isin(flammableSolids_categories)
            ),
            "selfReactive": pa.Column(
                nullable=True, checks=pa.Check.isin(selfReactive_categories)
            ),
            "pyrophoricLiquids": pa.Column(
                nullable=True, checks=pa.Check.isin(pyrophoricLiquids_categories)
            ),
            "pyrophoricSolids": pa.Column(
                nullable=True, checks=pa.Check.isin(pyrophoricSolids_categories)
            ),
            "selfHeating": pa.Column(
                nullable=True, checks=pa.Check.isin(selfHeating_categories)
            ),
            "substancesAndMixtures": pa.Column(
                nullable=True, checks=pa.Check.isin(substancesAndMixtures_categories)
            ),
            "oxidizingLiquids": pa.Column(
                nullable=True, checks=pa.Check.isin(oxidizingLiquids_categories)
            ),
            "oxidizingSolids": pa.Column(
                nullable=True, checks=pa.Check.isin(oxidizingSolids_categories)
            ),
            "organicPeroxides": pa.Column(
                nullable=True, checks=pa.Check.isin(organicPeroxides_categories)
            ),
            "corrosiveToMetals": pa.Column(
                nullable=True, checks=pa.Check.isin(corrosiveToMetals_categories)
            ),
            "desensitizedExplosives": pa.Column(
                nullable=True, checks=pa.Check.isin(desensitizedExplosives_categories)
            ),
            # 健康に対する有害性 / Health Hazards
            # acuteToxicityの区分はすべて同じ
            "acuteToxicityOral": pa.Column(
                nullable=True, checks=pa.Check.isin(acuteToxicity_categories)
            ),
            "acuteToxicityDermal": pa.Column(
                nullable=True, checks=pa.Check.isin(acuteToxicity_categories)
            ),
            "acuteToxicityInhalationGases": pa.Column(
                nullable=True, checks=pa.Check.isin(acuteToxicity_categories)
            ),
            "acuteToxicityInhalationVapours": pa.Column(
                nullable=True, checks=pa.Check.isin(acuteToxicity_categories)
            ),
            "acuteToxicityInhalationDusts": pa.Column(
                nullable=True, checks=pa.Check.isin(acuteToxicity_categories)
            ),
            "acuteToxicityInhalationMists": pa.Column(
                nullable=True, checks=pa.Check.isin(acuteToxicity_categories)
            ),
            "skinCorrosionIrritation": pa.Column(
                nullable=True, checks=pa.Check.isin(skinCorrosionIrritation_categories)
            ),
            "seriousEyeDamageIrritation": pa.Column(
                nullable=True,
                checks=pa.Check.isin(seriousEyeDamageIrritation_categories),
            ),
            "respiratorySensitization": pa.Column(
                nullable=True, checks=pa.Check.isin(respiratorySensitization_categories)
            ),
            "skinSensitization": pa.Column(
                nullable=True, checks=pa.Check.isin(skinSensitization_categories)
            ),
            "germCellMutagenicity": pa.Column(
                nullable=True, checks=pa.Check.isin(germCellMutagenicity_categories)
            ),
            "carcinogenicity": pa.Column(
                nullable=True, checks=pa.Check.isin(carcinogenicity_categories)
            ),
            "reproductiveToxicity": pa.Column(
                nullable=True, checks=pa.Check.isin(reproductiveToxicity_categories)
            ),
            # reproductiveToxicity_hazardは任意
            "reproductiveToxicity_hazard1": pa.Column(
                nullable=True, checks=pa.Check.isin(reproductiveToxicity_hazards)
            ),
            "reproductiveToxicity_hazard2": pa.Column(
                nullable=True, checks=pa.Check.isin(reproductiveToxicity_hazards)
            ),
            "reproductiveToxicity_hazard3": pa.Column(
                nullable=True, checks=pa.Check.isin(reproductiveToxicity_hazards)
            ),
            "reproductiveToxicity_hazard4": pa.Column(
                nullable=True, checks=pa.Check.isin(reproductiveToxicity_hazards)
            ),
            "reproductiveToxicity_hazard5": pa.Column(
                nullable=True, checks=pa.Check.isin(reproductiveToxicity_hazards)
            ),
            "reproductiveToxicity_hazard6": pa.Column(
                nullable=True, checks=pa.Check.isin(reproductiveToxicity_hazards)
            ),
            "reproductiveToxicity_hazard7": pa.Column(
                nullable=True, checks=pa.Check.isin(reproductiveToxicity_hazards)
            ),
            "reproductiveToxicity_hazard8": pa.Column(
                nullable=True, checks=pa.Check.isin(reproductiveToxicity_hazards)
            ),
            "reproductiveToxicity_hazard9": pa.Column(
                nullable=True, checks=pa.Check.isin(reproductiveToxicity_hazards)
            ),
            "specificTargetOrganToxicitySingleExposure": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_categories),
            ),
            # specificTargetOrganToxicitySingleExposure_hazardは任意
            "specificTargetOrganToxicitySingleExposure_hazard1": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicitySingleExposure_hazard2": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicitySingleExposure_hazard3": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicitySingleExposure_hazard4": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicitySingleExposure_hazard5": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicitySingleExposure_hazard6": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicitySingleExposure_hazard7": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicitySingleExposure_hazard8": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicitySingleExposure_hazard9": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicityRepeatedExposure": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_categories),
            ),
            # specificTargetOrganToxicityRepeatedExposure_hazardは任意
            "specificTargetOrganToxicityRepeatedExposure_hazard1": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard2": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard3": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard4": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard5": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard6": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard7": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard8": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "specificTargetOrganToxicityRepeatedExposure_hazard9": pa.Column(
                nullable=True,
                checks=pa.Check.isin(specificTargetOrganToxicityExposure_hazards),
            ),
            "aspirationHazard": pa.Column(
                nullable=True, checks=pa.Check.isin(aspirationHazard_categories)
            ),
            # 環境に対する有害 / Environmental Hazards
            "hazardousToTheAquaticEnvironmentAcute": pa.Column(
                nullable=True,
                checks=pa.Check.isin(hazardousToTheAquaticEnvironmentAcute_categories),
            ),
            "hazardousToTheAquaticEnvironmentLongTerm": pa.Column(
                nullable=True,
                checks=pa.Check.isin(
                    hazardousToTheAquaticEnvironmentLongTerm_categories
                ),
            ),
            "hazardousToTheOzoneLayer": pa.Column(
                nullable=True, checks=pa.Check.isin(hazardousToTheOzoneLayer_categories)
            ),
        },
        strict=True,
    )
    try:
        result_df = section2_schema.validate(df, lazy=True)
        return {"section_2": {}}
    except pa.errors.SchemaErrors as err:
        section2_error["section_2"] = error_merge(
            error_to_dict(err), section2_error["section_2"]
        )
        return section2_error


def section3_validation(file_path):
    sheet_name = "第3章 - Section 3"
    skiprows = 2
    usecols = [
        "id",
        "product_name",
        "chemical_name",
        "concentration",
        "cas_number_1",
        "cas_number_2",
        "cas_number_3",
        "cas_number_4",
        "cas_number_5",
        "cas_number_6",
        "cas_number_7",
        "cas_number_8",
        "cas_number_9",
        "cas_number_10",
        "encs_number_1",
        "encs_number_2",
        "encs_number_3",
        "encs_number_4",
        "encs_number_5",
        "ishl_number_1",
        "ishl_number_2",
        "ishl_number_3",
        "ishl_number_4",
        "ishl_number_5",
    ]
    # dtype='str'で型指定
    df = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=usecols,
        engine="openpyxl",
        dtype="str",
    )
    # idが連番になっていない行を削除
    df = drop_no_id_rows(df)
    nrows = len(df.index)
    error_msg = "半角英数字とハイフンのみ使用可能です"
    # バリデーション
    section3_schema = pa.DataFrameSchema(
        {
            "id": pa.Column(nullable=False),
            "product_name": pa.Column(nullable=True),
            "chemical_name": pa.Column(nullable=False),
            "concentration": pa.Column(nullable=False),
            "cas_number_1": pa.Column(
                nullable=False,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "cas_number_2": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "cas_number_3": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "cas_number_4": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "cas_number_5": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "cas_number_6": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "cas_number_7": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "cas_number_8": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "cas_number_9": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "cas_number_10": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "encs_number_1": pa.Column(
                nullable=False,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "encs_number_2": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "encs_number_3": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "encs_number_4": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "encs_number_5": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "ishl_number_1": pa.Column(
                nullable=False,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    ),
                ],
            ),
            "ishl_number_2": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "ishl_number_3": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "ishl_number_4": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
            "ishl_number_5": pa.Column(
                nullable=True,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
        },
        strict=True,
    )
    try:
        result_df = section3_schema.validate(df, lazy=True)
        return {"section_3": {}}
    except pa.errors.SchemaErrors as err:
        return {"section_3": error_to_dict(err)}


def section8_validation(filepath):
    sheet_name = "第8章 - Section 8"
    skiprows = 2
    # 使用するカラム
    usecols = [
        "id",
        "product_name",
        "acgih_category",
        "acgih_ppm",
        "acgih_mg_m3",
        "acgih_other",
        "jsoh_category",
        "jsoh_dustclass",
        "jsoh_dusttype",
        "jsoh_ppm",
        "jsoh_mg_m3",
        "jsoh_other",
        "dnel_concerned",
        "dnel_term",
        "dnel_path",
        "dnel_method",
        "dnel_ppm",
        "dnel_1_mg_m3",
        "dnel_1_other",
        "skin_protection",
    ]
    # validation用のList
    acgih_categories = ["TLV-TWA", "TLV-STEL", "C(Ceiling)", "-"]
    jsoh_categories = [
        "許容濃度 ; Allowable Concentration",
        "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling",
        "-",
    ]
    jsoh_dustclasses = ["第1種粉塵 ; Class1", "第2種粉塵 ; Class2", "第3種粉塵 ; Class3", "-"]
    jsoh_dusttypes = ["吸入性粉じん ; Inhalant", "総粉じん ; Total", "その他 ; Other", "-"]
    dnel_concerned_list = ["作業者 ; Worker", "消費者 ; Consumer DNEL", "その他 ; Other", "-"]
    dnel_terms = ["Long-term", "Short-term", "-"]
    dnel_paths = ["経皮 ; Dermal", "吸入 ; Inhalation", "経口 ; Oral", "その他 ; Other", "-"]
    dnel_methods = ["Systemic", "Local", "-"]
    skin_protection_labels = ["あり", "-"]

    # 第1章のデータ取得
    product_names = get_cells_from_section1_by_column_name(
        column_name="product_name", filepath=filepath
    )
    product_name_error = "第1章の製品名に含まれない名称です"
    # バリデーション
    section8_schema = pa.DataFrameSchema(
        {
            "id": pa.Column(nullable=False),
            "product_name": pa.Column(
                nullable=False,
                checks=[pa.Check.isin(product_names, error=product_name_error)],
            ),
            "acgih_category": pa.Column(
                nullable=False, checks=pa.Check.isin(acgih_categories)
            ),
            "acgih_ppm": pa.Column(nullable=True),
            "acgih_mg_m3": pa.Column(nullable=True),
            "acgih_other": pa.Column(nullable=True),
            "jsoh_category": pa.Column(
                nullable=False, checks=pa.Check.isin(jsoh_categories)
            ),
            "jsoh_dustclass": pa.Column(
                nullable=False, checks=pa.Check.isin(jsoh_dustclasses)
            ),
            "jsoh_dusttype": pa.Column(
                nullable=False, checks=pa.Check.isin(jsoh_dusttypes)
            ),
            "jsoh_ppm": pa.Column(nullable=True),
            "jsoh_mg_m3": pa.Column(nullable=True),
            "jsoh_other": pa.Column(nullable=True),
            "dnel_concerned": pa.Column(
                nullable=False, checks=pa.Check.isin(dnel_concerned_list)
            ),
            "dnel_term": pa.Column(nullable=False, checks=pa.Check.isin(dnel_terms)),
            "dnel_path": pa.Column(nullable=False, checks=pa.Check.isin(dnel_paths)),
            "dnel_method": pa.Column(
                nullable=False, checks=pa.Check.isin(dnel_methods)
            ),
            "dnel_ppm": pa.Column(nullable=True),
            "dnel_1_mg_m3": pa.Column(nullable=True),
            "dnel_1_other": pa.Column(nullable=True),
            "skin_protection": pa.Column(nullable=True),
        },
        strict=True,
    )
    section8_error = {"section_8": {}}
    # skin protectionのチェック
    df = pd.read_excel(
        filepath,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=usecols,
        engine="openpyxl",
        dtype="str",
    )
    if df.at[0, "skin_protection"] not in ["あり", "-"]:
        section8_error["section_8"] = {1: {"skin_protection": "不正な値です"}}
    try:
        df = drop_no_id_rows(df)
        section8_schema.validate(df, lazy=True)
        return section8_error
    except pa.errors.SchemaErrors as err:
        section8_error["section_8"] = error_merge(
            error_to_dict(err), section8_error["section_8"]
        )
        return section8_error


def section8_acgih_validation(filepath):
    sheet_name = "第8章 - Section 8 (ACGIH)"
    skiprows = 2
    # validation用のList
    acgih_categories = ["TLV-TWA", "TLV-STEL", "C(Ceiling)", "-"]

    # バリデーション
    section8_schema = pa.DataFrameSchema(
        {
            "id": pa.Column(nullable=False),
            "product_name": pa.Column(nullable=False),
            "chemical_name": pa.Column(nullable=True),
            "cas_number_1": pa.Column(nullable=True),
            "cas_number_2": pa.Column(nullable=True),
            "cas_number_3": pa.Column(nullable=True),
            "cas_number_4": pa.Column(nullable=True),
            "cas_number_5": pa.Column(nullable=True),
            "cas_number_6": pa.Column(nullable=True),
            "cas_number_7": pa.Column(nullable=True),
            "cas_number_8": pa.Column(nullable=True),
            "cas_number_9": pa.Column(nullable=True),
            "cas_number_10": pa.Column(nullable=True),
            "acgih_category": pa.Column(
                nullable=False, checks=pa.Check.isin(acgih_categories)
            ),
            "acgih_ppm": pa.Column(nullable=True),
            "acgih_mg_m3": pa.Column(nullable=True),
            "acgih_other": pa.Column(nullable=True),
        },
        strict=True,
    )
    section8_acgih_error = {"sds_section_8_acgih": {}}
    df = pd.read_excel(
        filepath,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=COLUMN_SECTION8_ACGIH,
        engine="openpyxl",
        dtype="str",
    )

    try:
        df = drop_no_id_rows(df)
        section8_schema.validate(df, lazy=True)
        return section8_acgih_error
    except pa.errors.SchemaErrors as err:
        section8_acgih_error["sds_section_8_acgih"] = error_merge(
            error_to_dict(err), section8_acgih_error["sds_section_8_acgih"]
        )
        return section8_acgih_error


def section8_jsoh_validation(filepath):
    sheet_name = "第8章 - Section 8 (日本産業衛生学会)"
    skiprows = 2

    # validation用のList
    jsoh_categories = [
        "許容濃度 ; Allowable Concentration",
        "最大許容濃度 ; Maximum Permissible Concentration ; Ceiling",
        "-",
    ]
    jsoh_dustclasses = ["第1種粉塵 ; Class1", "第2種粉塵 ; Class2", "第3種粉塵 ; Class3", "-"]
    jsoh_dusttypes = ["吸入性粉じん ; Inhalant", "総粉じん ; Total", "その他 ; Other", "-"]

    # バリデーション
    section8_schema = pa.DataFrameSchema(
        {
            "id": pa.Column(nullable=False),
            "product_name": pa.Column(nullable=False),
            "chemical_name": pa.Column(nullable=True),
            "cas_number_1": pa.Column(nullable=True),
            "cas_number_2": pa.Column(nullable=True),
            "cas_number_3": pa.Column(nullable=True),
            "cas_number_4": pa.Column(nullable=True),
            "cas_number_5": pa.Column(nullable=True),
            "cas_number_6": pa.Column(nullable=True),
            "cas_number_7": pa.Column(nullable=True),
            "cas_number_8": pa.Column(nullable=True),
            "cas_number_9": pa.Column(nullable=True),
            "cas_number_10": pa.Column(nullable=True),
            "jsoh_category": pa.Column(
                nullable=False, checks=pa.Check.isin(jsoh_categories)
            ),
            "jsoh_dustclass": pa.Column(
                nullable=False, checks=pa.Check.isin(jsoh_dustclasses)
            ),
            "jsoh_dusttype": pa.Column(
                nullable=False, checks=pa.Check.isin(jsoh_dusttypes)
            ),
            "jsoh_ppm": pa.Column(nullable=True),
            "jsoh_mg_m3": pa.Column(nullable=True),
            "jsoh_other": pa.Column(nullable=True),
        },
        strict=True,
    )
    section8_jsoh_error = {"sds_section_8_jsoh": {}}
    df = pd.read_excel(
        filepath,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=COLUMN_SECTION8_JSOH,
        engine="openpyxl",
        dtype="str",
    )

    try:
        df = drop_no_id_rows(df)
        section8_schema.validate(df, lazy=True)
        return section8_jsoh_error
    except pa.errors.SchemaErrors as err:
        section8_jsoh_error["sds_section_8_jsoh"] = error_merge(
            error_to_dict(err), section8_jsoh_error["sds_section_8_jsoh"]
        )
        return section8_jsoh_error


def section8_dnel_dmel_validation(filepath):
    sheet_name = "第8章 - Section 8 (DNEL)"
    skiprows = 2

    # validation用のList
    dnel_concerned_list = ["作業者 ; Worker", "消費者 ; Consumer DNEL", "その他 ; Other", "-"]
    dnel_terms = ["Long-term", "Short-term", "-"]
    dnel_paths = ["経皮 ; Dermal", "吸入 ; Inhalation", "経口 ; Oral", "その他 ; Other", "-"]
    dnel_methods = ["Systemic", "Local", "-"]

    # バリデーション
    section8_schema = pa.DataFrameSchema(
        {
            "id": pa.Column(nullable=False),
            "product_name": pa.Column(nullable=False),
            "chemical_name": pa.Column(nullable=True),
            "cas_number_1": pa.Column(nullable=True),
            "cas_number_2": pa.Column(nullable=True),
            "cas_number_3": pa.Column(nullable=True),
            "cas_number_4": pa.Column(nullable=True),
            "cas_number_5": pa.Column(nullable=True),
            "cas_number_6": pa.Column(nullable=True),
            "cas_number_7": pa.Column(nullable=True),
            "cas_number_8": pa.Column(nullable=True),
            "cas_number_9": pa.Column(nullable=True),
            "cas_number_10": pa.Column(nullable=True),
            "dnel_concerned": pa.Column(
                nullable=False, checks=pa.Check.isin(dnel_concerned_list)
            ),
            "dnel_term": pa.Column(nullable=False, checks=pa.Check.isin(dnel_terms)),
            "dnel_path": pa.Column(nullable=False, checks=pa.Check.isin(dnel_paths)),
            "dnel_method": pa.Column(
                nullable=False, checks=pa.Check.isin(dnel_methods)
            ),
            "dnel_ppm": pa.Column(nullable=True),
            "dnel_1_mg_m3": pa.Column(nullable=True),
            "dnel_1_other": pa.Column(nullable=True),
        },
        strict=True,
    )
    section8_error = {"sds_section_8_dnel_dmel": {}}
    # skin protectionのチェック
    df = pd.read_excel(
        filepath,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=COLUMN_SECTION8_DNEL_DMEL,
        engine="openpyxl",
        dtype="str",
    )

    try:
        df = drop_no_id_rows(df)
        section8_schema.validate(df, lazy=True)
        return section8_error
    except pa.errors.SchemaErrors as err:
        section8_error["sds_section_8_dnel_dmel"] = error_merge(
            error_to_dict(err), section8_error["sds_section_8_dnel_dmel"]
        )
        return section8_error


def section8_skin_protection_validation(filepath):
    sheet_name = "第8章 - Section 8 （保護具）"
    skiprows = 2
    skin_protection_labels = ["あり", "-"]

    # バリデーション
    section8_schema = pa.DataFrameSchema(
        {"skin_protection": pa.Column(nullable=True),}, strict=True,
    )
    section8_error = {"sds_section_8_skin_protection": {}}
    # skin protectionのチェック
    df = pd.read_excel(
        filepath,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=COLUMN_SECTION8_SKIN_PROTECTION,
        engine="openpyxl",
        dtype="str",
    )
    if df.at[0, "skin_protection"] not in ["あり", "-"]:
        section8_error["sds_section_8_skin_protection"] = {
            1: {"skin_protection": "不正な値です"}
        }
    try:
        section8_schema.validate(df, lazy=True)
        return section8_error
    except pa.errors.SchemaErrors as err:
        section8_error["sds_section_8_skin_protection"] = error_merge(
            error_to_dict(err), section8_error["sds_section_8_skin_protection"]
        )
        return section8_error


def section9_validation(file_path):
    sheet_name = "第9章 - Section 9"
    skiprows = 2
    usecols = [
        "id",
        "product_name",
        "appearance",
        "flashPoint_1",
        "flashPoint_2",
        "flashPoint_3",
        "flashPoint_4",
        "flashPoint_5",
        "physicalState",
        "form",
        "measurementMethod_1",
        "measurementMethod_2",
        "measurementMethod_3",
        "measurementMethod_4",
        "measurementMethod_5",
    ]
    # dtype='str'で型指定
    df = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=usecols,
        engine="openpyxl",
        dtype="str",
    )
    # idが連番になっていない行を削除
    df = drop_no_id_rows(df)
    # バリデーション
    validation9_schema = pa.DataFrameSchema(
        {
            "id": pa.Column(nullable=False),
            "product_name": pa.Column(nullable=True),
            "appearance": pa.Column(nullable=False),
            "flashPoint_1": pa.Column(nullable=False),
            "flashPoint_2": pa.Column(nullable=True),
            "flashPoint_3": pa.Column(nullable=True),
            "flashPoint_4": pa.Column(nullable=True),
            "flashPoint_5": pa.Column(nullable=True),
            "physicalState": pa.Column(nullable=False),
            "form": pa.Column(nullable=False),
            "measurementMethod_1": pa.Column(nullable=False),
            "measurementMethod_2": pa.Column(nullable=True),
            "measurementMethod_3": pa.Column(nullable=True),
            "measurementMethod_4": pa.Column(nullable=True),
            "measurementMethod_5": pa.Column(nullable=True),
        },
        strict=True,
    )
    try:
        result_df = validation9_schema.validate(df, lazy=True)
        return {"section_9": {}}
    except pa.errors.SchemaErrors as err:
        return {"section_9": error_to_dict(err)}


def section14_validation(file_path):
    sheet_name = "第14章 - Section 14"
    skiprows = 2
    usecols = ["id", "unNumber"]
    # dtype='str'で型指定
    df = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        skiprows=skiprows,
        usecols=usecols,
        engine="openpyxl",
        dtype="str",
    )
    # idが連番になっていない行を削除
    df = drop_no_id_rows(df)
    nrows = len(df.index)
    error_msg = "半角英数字とハイフンのみ使用可能です"
    # バリデーション
    section14_schema = pa.DataFrameSchema(
        {
            "id": pa.Column(nullable=False),
            "unNumber": pa.Column(
                nullable=False,
                checks=[
                    pa.Check(
                        lambda g: is_alphabets_and_numbers(g) == True,
                        element_wise=[True] * nrows,
                        error=error_msg,
                    )
                ],
            ),
        },
        strict=True,
    )
    try:
        result_df = section14_schema.validate(df, lazy=True)
        return {"section_14": {}}
    except pa.errors.SchemaErrors as err:
        return {"section_14": error_to_dict(err)}


def is_properly_filled(cells):
    """
    正しく入力されているか調べる
    """
    try:
        # 1行目がない場合
        if pd.isna(cells[0]):
            # すべての選択肢が空欄である必要がある
            for cell in cells[0:3]:
                if not pd.isna(cell):
                    return False
            # 自由記述欄は必ず記載
            if (4 in cells) and pd.isna(cells[4]):
                return False
        # 1行目がある場合
        else:
            # 自由記述欄は必ず空欄
            if (4 in cells) and not pd.isna(cells[4]):
                return False
        return True
    except ValueError:
        return False


def error_merge(target, source):
    merged_error = dict(list(target.items()) + list(source.items()))
    # 上記の方法では同じindexの内容が上書きされてしまう
    for key, value in merged_error.items():
        if key in target:
            merged_error[key].update(target[key])
    # indexでソート
    return dict(sorted(merged_error.items()))
