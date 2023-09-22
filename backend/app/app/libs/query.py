from typing import List


def generateRegexQuery(keywordList: List[str] = []) -> str:
    # AND条件の例: ^(?=.*みそ)(?=.*しょうゆ)(?=.*しお).*$

    query = "^"
    for keyword in keywordList:
        query += f"(?=.*{keyword})"
    query += ".*$"

    return query


def generateRegex(keyword: str = '') -> str:
    query = f"^(?=.*{keyword}).*$"

    return query
