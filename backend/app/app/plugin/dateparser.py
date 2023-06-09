import datetime
import re
import unicodedata
from typing import Union, Optional

import dateparser

from app.constant.constant import ERA_DICT


def convertDate(text) -> Union[datetime.date, None]:
    # 正規化
    normalized_text = unicodedata.normalize("NFKC", text)

    # dateparserを使った日付の抽出
    date = dateparser.parse(normalized_text)
    if date is not None:
        return date.date()

    # dateparserで抽出できなかったテキストは和暦として処理
    # 年月日を抽出
    pattern = r"(?P<era>{eraList})(?P<year>[0-9]{{1,2}}|元)年(?P<month>[0-9]{{1,2}})月(?P<day>[0-9]{{1,2}})日".format(
        eraList="|".join(ERA_DICT.keys())
    )
    date = re.search(pattern, normalized_text)

    # 抽出できなかったら終わり
    if date is None:
        return None

    # 年を変換
    year = 1900
    for era, startYear in ERA_DICT.items():
        if date.group("era") == era:
            if date.group("year") == "元":
                year = ERA_DICT[era]
            else:
                year = ERA_DICT[era] + int(date.group("year")) - 1

    # date型に変換して返す
    return datetime.date(year, int(date.group("month")), int(date.group("day")))


def parse_datetime_string(
    datetime_string: Optional[str],
) -> Optional[datetime.datetime]:
    if datetime_string is None:
        return None

    return datetime.datetime.strptime(datetime_string, "%Y-%m-%dT%H:%M:%S.%f%z")
