def to_minutes(hours, minutes):
    """時間と分を、合計の分に変換する。"""
    if hours < 0 or minutes < 0:
        raise ValueError("負の値は使えません")
    return hours * 60 + minutes
