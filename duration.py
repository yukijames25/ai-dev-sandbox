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
