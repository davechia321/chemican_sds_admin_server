from app.constant.enum import Section2GHSCategoryId, Section2GHSItemId, SignalWordId

request_sds_section0_from_ai = {
    "published_at": "2021-01-01",
    "revised_at": "2021-01-01",
}

request_sds_product_body_from_ai = {
    "id": 0,
    "name": "0",
    "sds_id": '',
    "sds_section2_label": {
        "id": 0,
        "sds_id": '',
        "sds_product_id": 0,
        "bomb": False,
        "fire": False,
        "fire_circle": False,
        "gas": False,
        "toxic": False,
        "corrosion": False,
        "exclamation": False,
        "health": False,
        "environment": False,
        "signal_words": 'なし',
        "signal_word_id": SignalWordId.NONE.value,
        "deleted_at": None,
    },
    "sds_section2_list": [
        {
            "id": 0,
            "sds_id": '',
            "sds_product_id": 0,
            "item_id": item_id,
            "category_id": Section2GHSCategoryId.DEFAULT,
            "sds_section2_hazard_list": [],
            "deleted_at": None,
        }
        for item_id in Section2GHSItemId
    ],
    "sds_section3": {
        "sds_id": '',
        "sds_product_id": 0,
        "composition_id": 0,
        "deleted_at": None,
        "material_list": [],
        "impurity_list": [],
    },
    "sds_section1_importers": [],
    "sds_section1_manufacturers": [],
    "sds_section8_jsoh_list": [],
    "sds_section8_dnel_dmel_list": [],
    "sds_section8_acgih_list": [],
    "sds_section9_list": [],
    "sds_section9_flash_point_list": [],
    "sds_section9_boiling_point_list": [],
    "sds_section15_list": [],
}
