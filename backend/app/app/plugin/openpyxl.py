import datetime
import re
from itertools import zip_longest
from typing import List, Optional

from app.constant.enum import StatusId
from app.models.sds import Sds
from app.models.sds_section1 import (SdsSection1Importer,
                                     SdsSection1Manufacturer)
from app.models.sds_section2_ghs import (
    SdsSection2GhsReproductiveToxicity, SdsSection2GhsToxicityRepeatedExposure,
    SdsSection2GhsToxicitySingleExposure)
from app.models.sds_section3 import SdsSection3Cas
from dateutil.relativedelta import relativedelta


def illegal_char_remover(data):
    ILLEGAL_CHARACTERS_RE = re.compile(
        r"[\000-\010]|[\013-\014]|[\016-\037]|[\x00-\x1f\x7f-\x9f]|[\uffff]"
    )
    """Remove ILLEGAL CHARACTER."""
    if isinstance(data, str):
        return ILLEGAL_CHARACTERS_RE.sub("", data)
    else:
        return data


def write_list_2d(sheet, l_2d, start_row=1, start_col=1):
    for y, row in enumerate(l_2d):
        for x, cell in enumerate(row):
            value = illegal_char_remover(l_2d[y][x])
            sheet.cell(row=start_row + y, column=start_col + x, value=value)


def get_item_from_list(array: List, index: int) -> str:
    if index >= len(array):
        return "-"
    else:
        return array[index]


def get_manufacturer_from_list(
    array: List[SdsSection1Manufacturer], index: int
) -> SdsSection1Manufacturer:
    if index >= len(array):
        return SdsSection1Manufacturer(
            sds_id="", sds_product_id=0, name="-", address="-", phone="-"
        )
    else:
        return array[index]


def get_importer_from_list(
    array: List[SdsSection1Importer], index: int
) -> SdsSection1Importer:
    if index >= len(array):
        return SdsSection1Importer(
            sds_id="", sds_product_id=0, name="-", address="-", phone="-"
        )
    else:
        return array[index]


def get_reproductive_toxicities_from_list(
    array: List[SdsSection2GhsReproductiveToxicity], index: int
) -> SdsSection2GhsReproductiveToxicity:
    if index >= len(array):
        return SdsSection2GhsReproductiveToxicity(
            sds_id="", sds_product_id="", text="-", deleted_at=None
        )
    else:
        return array[index]


def get_single_exposure_from_list(
    array: List[SdsSection2GhsToxicitySingleExposure], index: int
) -> SdsSection2GhsToxicitySingleExposure:
    if index >= len(array):
        return SdsSection2GhsToxicitySingleExposure(
            sds_id="", sds_product_id="", text="-", deleted_at=None
        )
    else:
        return array[index]


def get_multiple_exposure_from_list(
    array: List[SdsSection2GhsToxicityRepeatedExposure], index: int
) -> SdsSection2GhsToxicityRepeatedExposure:
    if index >= len(array):
        return SdsSection2GhsToxicityRepeatedExposure(
            sds_id="", sds_product_id="", text="-", deleted_at=None
        )
    else:
        return array[index]


def get_section3_cas_from_list(
    array: List[SdsSection3Cas], index: int
) -> SdsSection3Cas:
    if index >= len(array):
        return SdsSection3Cas(
            sds_id="", sds_section3_id=0, cas_number="-", deleted_at=None
        )
    else:
        return array[index]


def convertBoolToLabel(boolean: bool) -> str:
    if boolean is True:
        return "該当あり"
    else:
        return "-"


def formatDate(timestamp: Optional[datetime.date]) -> str:
    if timestamp is None:
        return "-"
    else:
        return timestamp.isoformat()


def isExpired(date: Optional[datetime.date], text: str = "5年経過") -> str:
    if date is None:
        return "-"
    fiveYearsAgo = datetime.datetime.now().date() - relativedelta(years=5)
    if fiveYearsAgo > date:
        return text
    else:
        return "-"


def get_subdata_list(text: str) -> List[str]:
    m = re.findall(r"\(.+\)", text)
    if len(m) > 0:
        # ()の中身を取り出す
        res = m[0][1:-1]
        return res.split("|")

    return []


def get_law_names(string, type):
    split_string = string.split(";")
    if len(split_string) == 1:
        return string
    cleaned_list = [s.strip() for s in split_string]
    if type == "law":
        law_name = cleaned_list[0]
    if type == "law_abbreviation":
        law_name = cleaned_list[1]
    return law_name


def parseSdsSection0(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section0 = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            StatusId(sds.status_id).to_string(),
            sds.note,
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
    ]
    for i in range(len(section0)):
        section0[i][0] = start_row + i + 1

    return section0


def parseSdsSection1(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section1 = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            get_manufacturer_from_list(product.sds_section1_manufacturers, 0).name,
            get_manufacturer_from_list(product.sds_section1_manufacturers, 0).address,
            get_item_from_list(
                get_manufacturer_from_list(
                    product.sds_section1_manufacturers, 0
                ).phone.split("|"),
                0,
            ),
            get_item_from_list(
                get_manufacturer_from_list(
                    product.sds_section1_manufacturers, 0
                ).phone.split("|"),
                1,
            ),
            get_item_from_list(
                get_manufacturer_from_list(
                    product.sds_section1_manufacturers, 0
                ).phone.split("|"),
                2,
            ),
            get_item_from_list(
                get_manufacturer_from_list(
                    product.sds_section1_manufacturers, 0
                ).phone.split("|"),
                3,
            ),
            get_item_from_list(
                get_manufacturer_from_list(
                    product.sds_section1_manufacturers, 0
                ).phone.split("|"),
                4,
            ),
            get_importer_from_list(product.sds_section1_importers, 0).name,
            get_importer_from_list(product.sds_section1_importers, 0).address,
            get_item_from_list(
                get_importer_from_list(product.sds_section1_importers, 0).phone.split(
                    "|"
                ),
                0,
            ),
            get_item_from_list(
                get_importer_from_list(product.sds_section1_importers, 0).phone.split(
                    "|"
                ),
                1,
            ),
            get_item_from_list(
                get_importer_from_list(product.sds_section1_importers, 0).phone.split(
                    "|"
                ),
                2,
            ),
            get_item_from_list(
                get_importer_from_list(product.sds_section1_importers, 0).phone.split(
                    "|"
                ),
                3,
            ),
            get_item_from_list(
                get_importer_from_list(product.sds_section1_importers, 0).phone.split(
                    "|"
                ),
                4,
            ),
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
    ]
    for i in range(len(section1)):
        section1[i][0] = start_row + i + 1

    return section1


def parseSdsSection2(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section2 = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            "ラベルあり" if product.sds_section2_label.bomb is True else "-",
            "ラベルあり" if product.sds_section2_label.fire is True else "-",
            "ラベルあり" if product.sds_section2_label.fire_circle is True else "-",
            "ラベルあり" if product.sds_section2_label.gas is True else "-",
            "ラベルあり" if product.sds_section2_label.corrosion is True else "-",
            "ラベルあり" if product.sds_section2_label.toxic is True else "-",
            "ラベルあり" if product.sds_section2_label.exclamation is True else "-",
            "ラベルあり" if product.sds_section2_label.health is True else "-",
            "ラベルあり" if product.sds_section2_label.environment is True else "-",
            product.sds_section2_label.signal_words,
            product.sds_section2_ghs.explosives,
            product.sds_section2_ghs.flammable_gases,
            product.sds_section2_ghs.aerosols,
            product.sds_section2_ghs.oxidizing_gases,
            product.sds_section2_ghs.gases_under_pressure,
            product.sds_section2_ghs.flammable_liquids,
            product.sds_section2_ghs.flammable_solids,
            product.sds_section2_ghs.self_reactive,
            product.sds_section2_ghs.pyrophoric_liquids,
            product.sds_section2_ghs.pyrophoric_solids,
            product.sds_section2_ghs.self_heating,
            product.sds_section2_ghs.substances_and_mixtures,
            product.sds_section2_ghs.oxidizing_liquids,
            product.sds_section2_ghs.oxidizing_solids,
            product.sds_section2_ghs.organic_peroxides,
            product.sds_section2_ghs.corrosive_to_metals,
            product.sds_section2_ghs.desensitized_explosives,
            product.sds_section2_ghs.acute_toxicity_oral,
            product.sds_section2_ghs.acute_toxicity_dermal,
            product.sds_section2_ghs.acute_toxicity_inhalation_gases,
            product.sds_section2_ghs.acute_toxicity_inhalation_vapours,
            product.sds_section2_ghs.acute_toxicity_inhalation_dusts,
            product.sds_section2_ghs.acute_toxicity_inhalation_mists,
            product.sds_section2_ghs.skin_corrosion_irritation,
            product.sds_section2_ghs.serious_eye_damage_irritation,
            product.sds_section2_ghs.respiratory_sensitization,
            product.sds_section2_ghs.skin_sensitization,
            product.sds_section2_ghs.germ_cell_mutagenicity,
            product.sds_section2_ghs.carcinogenicity,
            # 生殖毒性
            get_reproductive_toxicities_from_list(
                product.sds_section2_ghs_reproductive_toxicities, 0
            ).text.split("(")[0],
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 0
                    ).text
                ),
                0,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 0
                    ).text
                ),
                1,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 0
                    ).text
                ),
                2,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 0
                    ).text
                ),
                3,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 0
                    ).text
                ),
                4,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 0
                    ).text
                ),
                5,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 0
                    ).text
                ),
                6,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 0
                    ).text
                ),
                7,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 0
                    ).text
                ),
                8,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 0
                    ).text
                ),
                9,
            ),
            get_reproductive_toxicities_from_list(
                product.sds_section2_ghs_reproductive_toxicities, 1
            ).text.split("(")[0],
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 1
                    ).text
                ),
                0,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 1
                    ).text
                ),
                1,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 1
                    ).text
                ),
                2,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 1
                    ).text
                ),
                3,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 1
                    ).text
                ),
                4,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 1
                    ).text
                ),
                5,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 1
                    ).text
                ),
                6,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 1
                    ).text
                ),
                7,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 1
                    ).text
                ),
                8,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 1
                    ).text
                ),
                9,
            ),
            get_reproductive_toxicities_from_list(
                product.sds_section2_ghs_reproductive_toxicities, 2
            ).text.split("(")[0],
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 2
                    ).text
                ),
                0,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 2
                    ).text
                ),
                1,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 2
                    ).text
                ),
                2,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 2
                    ).text
                ),
                3,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 2
                    ).text
                ),
                4,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 2
                    ).text
                ),
                5,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 2
                    ).text
                ),
                6,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 2
                    ).text
                ),
                7,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 2
                    ).text
                ),
                8,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 2
                    ).text
                ),
                9,
            ),
            get_reproductive_toxicities_from_list(
                product.sds_section2_ghs_reproductive_toxicities, 3
            ).text.split("(")[0],
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 3
                    ).text
                ),
                0,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 3
                    ).text
                ),
                1,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 3
                    ).text
                ),
                2,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 3
                    ).text
                ),
                3,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 3
                    ).text
                ),
                4,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 3
                    ).text
                ),
                5,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 3
                    ).text
                ),
                6,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 3
                    ).text
                ),
                7,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 3
                    ).text
                ),
                8,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_reproductive_toxicities_from_list(
                        product.sds_section2_ghs_reproductive_toxicities, 3
                    ).text
                ),
                9,
            ),
            # 単回暴露
            get_single_exposure_from_list(
                product.sds_section2_ghs_toxicity_single_exposures, 0
            ).text.split("(")[0],
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 0
                    ).text
                ),
                0,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 0
                    ).text
                ),
                1,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 0
                    ).text
                ),
                2,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 0
                    ).text
                ),
                3,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 0
                    ).text
                ),
                4,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 0
                    ).text
                ),
                5,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 0
                    ).text
                ),
                6,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 0
                    ).text
                ),
                7,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 0
                    ).text
                ),
                8,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 0
                    ).text
                ),
                9,
            ),
            get_single_exposure_from_list(
                product.sds_section2_ghs_toxicity_single_exposures, 1
            ).text.split("(")[0],
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 1
                    ).text
                ),
                0,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 1
                    ).text
                ),
                1,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 1
                    ).text
                ),
                2,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 1
                    ).text
                ),
                3,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 1
                    ).text
                ),
                4,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 1
                    ).text
                ),
                5,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 1
                    ).text
                ),
                6,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 1
                    ).text
                ),
                7,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 1
                    ).text
                ),
                8,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 1
                    ).text
                ),
                9,
            ),
            get_single_exposure_from_list(
                product.sds_section2_ghs_toxicity_single_exposures, 2
            ).text.split("(")[0],
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 2
                    ).text
                ),
                0,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 2
                    ).text
                ),
                1,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 2
                    ).text
                ),
                2,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 2
                    ).text
                ),
                3,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 2
                    ).text
                ),
                4,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 2
                    ).text
                ),
                5,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 2
                    ).text
                ),
                6,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 2
                    ).text
                ),
                7,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 2
                    ).text
                ),
                8,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_single_exposure_from_list(
                        product.sds_section2_ghs_toxicity_single_exposures, 2
                    ).text
                ),
                9,
            ),
            # 複数暴露
            get_multiple_exposure_from_list(
                product.sds_section2_ghs_toxicity_repeated_exposures, 0
            ).text.split("(")[0],
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 0
                    ).text
                ),
                0,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 0
                    ).text
                ),
                1,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 0
                    ).text
                ),
                2,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 0
                    ).text
                ),
                3,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 0
                    ).text
                ),
                4,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 0
                    ).text
                ),
                5,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 0
                    ).text
                ),
                6,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 0
                    ).text
                ),
                7,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 0
                    ).text
                ),
                8,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 0
                    ).text
                ),
                9,
            ),
            get_multiple_exposure_from_list(
                product.sds_section2_ghs_toxicity_repeated_exposures, 1
            ).text.split("(")[0],
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 1
                    ).text
                ),
                0,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 1
                    ).text
                ),
                1,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 1
                    ).text
                ),
                2,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 1
                    ).text
                ),
                3,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 1
                    ).text
                ),
                4,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 1
                    ).text
                ),
                5,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 1
                    ).text
                ),
                6,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 1
                    ).text
                ),
                7,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 1
                    ).text
                ),
                8,
            ),
            get_item_from_list(
                get_subdata_list(
                    get_multiple_exposure_from_list(
                        product.sds_section2_ghs_toxicity_repeated_exposures, 1
                    ).text
                ),
                9,
            ),
            product.sds_section2_ghs.aspiration_hazard,
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,
            product.sds_section2_ghs.hazardous_to_the_ozone_layer,
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
    ]
    for i in range(len(section2)):
        section2[i][0] = start_row + i + 1

    return section2


def parseSdsSection3(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section3 = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            section3.material_name,
            section3.concentration,
            get_section3_cas_from_list(section3.sds_section3_cas_list, 0).cas_number,
            get_section3_cas_from_list(section3.sds_section3_cas_list, 1).cas_number,
            get_section3_cas_from_list(section3.sds_section3_cas_list, 2).cas_number,
            get_section3_cas_from_list(section3.sds_section3_cas_list, 3).cas_number,
            get_section3_cas_from_list(section3.sds_section3_cas_list, 4).cas_number,
            get_section3_cas_from_list(section3.sds_section3_cas_list, 5).cas_number,
            get_section3_cas_from_list(section3.sds_section3_cas_list, 6).cas_number,
            get_section3_cas_from_list(section3.sds_section3_cas_list, 7).cas_number,
            get_section3_cas_from_list(section3.sds_section3_cas_list, 8).cas_number,
            get_section3_cas_from_list(section3.sds_section3_cas_list, 9).cas_number,
            get_item_from_list(section3.encs_number.split("|"), 0),
            get_item_from_list(section3.encs_number.split("|"), 1),
            get_item_from_list(section3.encs_number.split("|"), 2),
            get_item_from_list(section3.encs_number.split("|"), 3),
            get_item_from_list(section3.encs_number.split("|"), 4),
            get_item_from_list(section3.ishl_number.split("|"), 0),
            get_item_from_list(section3.ishl_number.split("|"), 1),
            get_item_from_list(section3.ishl_number.split("|"), 2),
            get_item_from_list(section3.ishl_number.split("|"), 3),
            get_item_from_list(section3.ishl_number.split("|"), 4),
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
        for section3 in product.sds_section3.material_list
    ]
    for i in range(len(section3)):
        section3[i][0] = start_row + i + 1

    return section3


def parseSdsSection8Acgih(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section8_acgih = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            material.material_name,
            *[
                cas.cas_number if cas is not None else "-"
                for cas, num in zip_longest(material.cas_list, range(10))
            ],
            sds_section8_acgih.category,
            sds_section8_acgih.ppm,
            sds_section8_acgih.amount,
            sds_section8_acgih.other,
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
        for sds_section8_acgih in product.sds_section8_acgih_list
        for material in sds_section8_acgih.material_list
    ]
    for i in range(len(section8_acgih)):
        section8_acgih[i][0] = start_row + i + 1

    return section8_acgih


def parseSdsSection8DnelDmel(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section8_dnel_dmel = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            material.material_name,
            *[
                cas.cas_number if cas is not None else "-"
                for cas, num in zip_longest(material.cas_list, range(10))
            ],
            sds_section8_dnel_dmel.category_user,
            sds_section8_dnel_dmel.category_term,
            sds_section8_dnel_dmel.category_dust_route,
            sds_section8_dnel_dmel.category_measurement,
            sds_section8_dnel_dmel.ppm,
            sds_section8_dnel_dmel.amount,
            sds_section8_dnel_dmel.other,
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
        for sds_section8_dnel_dmel in product.sds_section8_dnel_dmel_list
        for material in sds_section8_dnel_dmel.material_list
    ]
    for i in range(len(section8_dnel_dmel)):
        section8_dnel_dmel[i][0] = start_row + i + 1

    return section8_dnel_dmel


def parseSdsSection8Jsoh(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section8_jsoh = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            material.material_name,
            *[
                cas.cas_number if cas is not None else "-"
                for cas, num in zip_longest(material.cas_list, range(10))
            ],
            sds_section8_jsoh.category_concentration,
            sds_section8_jsoh.category_dust,
            sds_section8_jsoh.category_dust_respirable,
            sds_section8_jsoh.ppm,
            sds_section8_jsoh.amount,
            sds_section8_jsoh.other,
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
        for sds_section8_jsoh in product.sds_section8_jsoh_list
        for material in sds_section8_jsoh.material_list
    ]
    for i in range(len(section8_jsoh)):
        section8_jsoh[i][0] = start_row + i + 1

    return section8_jsoh


def parseSdsSection8SkinProtection(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section8_skin_protection = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            sds.sds_section8_list[0].skin_protection if sds.sds_section8_list else "-",
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
    ]
    for i in range(len(section8_skin_protection)):
        section8_skin_protection[i][0] = start_row + i + 1

    return section8_skin_protection


def parseSdsSection9(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section9 = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            section9.condition,
            section9.physical_condition,
            section9.form,
            get_item_from_list(section9.flash_point.split("|"), 0),
            get_item_from_list(section9.measurement_method.split("|"), 0),
            get_item_from_list(section9.flash_point.split("|"), 1),
            get_item_from_list(section9.measurement_method.split("|"), 1),
            get_item_from_list(section9.flash_point.split("|"), 2),
            get_item_from_list(section9.measurement_method.split("|"), 2),
            get_item_from_list(section9.flash_point.split("|"), 3),
            get_item_from_list(section9.measurement_method.split("|"), 3),
            get_item_from_list(section9.flash_point.split("|"), 4),
            get_item_from_list(section9.measurement_method.split("|"), 4),
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
        for section9 in product.sds_section9_list
    ]
    for i in range(len(section9)):
        section9[i][0] = start_row + i + 1

    return section9


def parseSdsSection14(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section14 = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            sds.sds_section14.un_number,
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
    ]
    for i in range(len(section14)):
        section14[i][0] = start_row + i + 1

    return section14


def parseSdsSection15(
    sdses: List[Sds], start_row: int = 0, start_serial_number: int = 0
):
    section15 = [
        [
            0,
            start_serial_number + i + 1,
            sds.name,
            formatDate(sds.published_at),
            formatDate(sds.revised_at),
            isExpired(sds.revised_at),
            product.name,
            material.material_name if material is not None else "-",
            *[
                cas.cas_number if cas is not None else "-"
                for cas, num in zip_longest(
                    (
                        material.cas_list
                        if material and material.cas_list
                        else [None] * 10
                    ),
                    range(10),
                )
            ],
            "該当"
            if sds_section15 and sds_section15.applicable is True
            else "非該当"
            if sds_section15 and sds_section15.applicable is False
            else "-",
            get_law_names(string=sds_section15.law, type="law")
            if sds_section15
            else "-",
            get_law_names(string=sds_section15.law, type="law_abbreviation")
            if sds_section15
            else "-",
            sds_section15.regulation1 if sds_section15 else "-",
            sds_section15.regulation2 if sds_section15 else "-",
            sds_section15.regulation3 if sds_section15 else "-",
            sds_section15.regulation4 if sds_section15 else "-",
            sds_section15.regulation5 if sds_section15 else "-",
        ]
        for i, sds in enumerate(sdses)
        for product in sds.sds_products
        for sds_section15 in (
            product.sds_section15_list if product.sds_section15_list else [None]
        )
        for material in (
            sds_section15.material_list
            if sds_section15 and sds_section15.material_list
            else [None]
        )
    ]
    for i in range(len(section15)):
        section15[i][0] = start_row + i + 1

    return section15
