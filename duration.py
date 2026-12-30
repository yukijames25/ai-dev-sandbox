import re

_DURATION_PATTERN = re.compile(r"(?:([0-9]+)時間)?(?:([0-9]+)分)?")


def to_minutes(hours, minutes):
    """時間と分を、合計の分に変換する。"""
    if hours < 0 or minutes < 0:
        raise ValueError("負の値は使えません")
    return hours * 60 + minutes


def format_minutes(total_minutes):
    """合計の分を「1時間30分」形式の文字列に変換する。"""
    if total_minutes < 0:
        raise ValueError("負の値は使えません")
    hours, minutes = divmod(total_minutes, 60)
    if hours == 0:
        return f"{minutes}分"
    if minutes == 0:
        return f"{hours}時間"
    return f"{hours}時間{minutes}分"


def parse_duration(text):
    """「1時間30分」形式の文字列を、合計の分(int)に変換する。"""
    if not isinstance(text, str):
        raise ValueError("文字列を指定してください")
    match = _DURATION_PATTERN.fullmatch(text)
    if match is None or text == "":
        raise ValueError(f"解釈できない形式です: {text!r}")
    hours, minutes = match.groups()
    return to_minutes(int(hours or 0), int(minutes or 0))
