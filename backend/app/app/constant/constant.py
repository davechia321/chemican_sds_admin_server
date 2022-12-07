MAX_FILE_SIZE = 5 * 1024 * 1024

ERA_DICT = {
    "明治": 1868,
    "大正": 1912,
    "昭和": 1926,
    "平成": 1989,
    "令和": 2019,
}

LABEL_DICT = {
    "0_Product_name": "0",
    "1_Manufacturer_Supplier_name": "1",
    "2_Manufacturer_Supplier_address": "2",
    "3_Manufacturer_Supplier_phone_number": "3",
    "7_GHS_classification": "7",
    "8_GHS_label_image": "8",
    "9_Chemical_name": "9",
    "10_CSCL_number": "10",
    "11_CAS_number": "11",
    "12_Content_percentage": "12",
    "19_Appearance_or_Physical_condition": "19",
    "20_Flash_point": "20",
    "21_UN_number": "21",
    "22_Update_date": "22",
    "25_measurement_method": "25",
    "26_Manufacturer_Supplier_email": "26",
    "27_Explosives": "27",
    "28_Flammable gases （including chemically unstable gases）": "28",
    "29_Aerosols": "29",
    "30_Oxidizing gases": "30",
    "31_Gases under pressure": "31",
    "32_Flammable liquids": "32",
    "33_Flammable solids": "33",
    "34_Self-reactive substances and mixtures": "34",
    "35_Pyrophoric liquids": "35",
    "36_Pyrophoric solids": "36",
    "37_Self-heating substances and mixtures": "37",
    "38_Substances and mixtures which, in contact with water, emit flamm": "38",
    "39_Oxidizing liquids": "39",
    "40_Oxidizing solids": "40",
    "41_Organic peroxides": "41",
    "42_Corrosive to metals": "42",
    "43_Desensitized explosives": "43",
    "44_Acute toxicity （Oral）": "44",
    "45_Acute toxicity （Dermal）": "45",
    "46_Acute toxicity （Inhalation: Gases）": "46",
    "47_Acute toxicity （Inhalation: Vapours）": "47",
    "48_Acute toxicity （Inhalation: Dusts and mists）": "48",
    "49_Skin corrosion/irritation": "49",
    "50_Serious eye damage/eye irritation": "50",
    "51_Respiratory sensitization": "51",
    "52_Skin sensitization": "52",
    "53_Germ cell mutagenicity": "53",
    "54_Carcinogenicity": "54",
    "55_Reproductive toxicity": "55",
    "56_Specific target organ toxicity - Single exposure": "56",
    "57_Specific target organ toxicity - Repeated exposure": "57",
    "58_Aspiration hazard": "58",
    "59_Hazardous to the aquatic environment （Acute）": "59",
    "60_Hazardous to the aquatic environment （Long-term）": "60",
    "61_Hazardous to the ozone layer": "61",
}

DEFAULT_DATA = {
    "section1": {
        "manufacturer": [
            {
                "1": {
                    "text": "",
                    "label": "1_Manufacturer_Supplier_name",
                    "section": 1,
                    "bbox": [0, 0, 0, 0],
                },
                "2": {
                    "text": "",
                    "label": "2_Manufacturer_Supplier_address",
                    "section": 1,
                    "bbox": [0, 0, 0, 0],
                },
                "3": {
                    "text": "",
                    "label": "3_Manufacturer_Supplier_phone_number",
                    "section": 1,
                    "bbox": [0, 0, 0, 0],
                },
            }
        ],
        "importer": [
            {
                "1": {
                    "text": "",
                    "label": "1_Manufacturer_Supplier_name",
                    "section": 1,
                    "bbox": [0, 0, 0, 0],
                },
                "2": {
                    "text": "",
                    "label": "2_Manufacturer_Supplier_address",
                    "section": 1,
                    "bbox": [0, 0, 0, 0],
                },
                "3": {
                    "text": "",
                    "label": "3_Manufacturer_Supplier_phone_number",
                    "section": 1,
                    "bbox": [0, 0, 0, 0],
                },
            }
        ],
    },
    "section2_ghs": {
        "bomb": {
            "text": "0",
            "label": "7_GHS_classification",
            "section": 2,
            "bbox": [0, 0, 0, 0],
        },
        "fire": {
            "text": "0",
            "label": "7_GHS_classification",
            "section": 2,
            "bbox": [0, 0, 0, 0],
        },
        "fire_circle": {
            "text": "0",
            "label": "7_GHS_classification",
            "section": 2,
            "bbox": [0, 0, 0, 0],
        },
        "gas": {
            "text": "0",
            "label": "7_GHS_classification",
            "section": 2,
            "bbox": [0, 0, 0, 0],
        },
        "corrosion": {
            "text": "0",
            "label": "7_GHS_classification",
            "section": 2,
            "bbox": [0, 0, 0, 0],
        },
        "toxic": {
            "text": "0",
            "label": "7_GHS_classification",
            "section": 2,
            "bbox": [0, 0, 0, 0],
        },
        "exclamation": {
            "text": "0",
            "label": "7_GHS_classification",
            "section": 2,
            "bbox": [0, 0, 0, 0],
        },
        "health": {
            "text": "0",
            "label": "7_GHS_classification",
            "section": 2,
            "bbox": [0, 0, 0, 0],
        },
        "environment": {
            "text": "0",
            "label": "7_GHS_classification",
            "section": 2,
            "bbox": [0, 0, 0, 0],
        },
    },
    "section2": {},
    "section3": [
        {
            "9": {
                "text": "",
                "label": "9_Chemical_name",
                "section": 3,
                "bbox": [0, 0, 0, 0],
            },
            "10": {
                "text": "",
                "label": "10_CSCL_number",
                "section": 3,
                "bbox": [0, 0, 0, 0],
            },
            "11": [
                {
                    "text": "",
                    "label": "11_CAS_number",
                    "section": 3,
                    "bbox": [0, 0, 0, 0],
                },
            ],
            "12": {
                "text": "",
                "label": "12_Content_percentage",
                "section": 3,
                "bbox": [0, 0, 0, 0],
            },
        }
    ],
    "section9": {
        value: {
            "text": "",
            "label": label,
            "section": 9,
            "bbox": [0, 0, 0, 0],
        }
        for label, value in LABEL_DICT.items()
        if label
        not in [
            "22_Update_date",
            "26_Manufacturer_Supplier_email",
            "0_Product_name",
            "1_Manufacturer_Supplier_name",
            "2_Manufacturer_Supplier_address",
            "3_Manufacturer_Supplier_phone_number",
            "8_GHS_label_image",
            "9_Chemical_name",
            "10_CSCL_number",
            "11_CAS_number",
            "12_Content_percentage",
        ]
    },
}
