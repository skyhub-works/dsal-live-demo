"""預約規則：表單校驗與截止判定（名額原子聯動見 routes 的條件 UPDATE）"""
import re
from datetime import date

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PHONE_RE = re.compile(r"^\+?[0-9][0-9\-\s]{5,19}$")


def current_date():
    """截止判定單一入口；測試以 monkeypatch 固定日期保證可復現"""
    return date.today()


def validate_payload(name, contact):
    """返回中文錯誤提示；None 表示校驗通過"""
    if not name:
        return "請填寫姓名"
    if not contact:
        return "請填寫聯絡方式"
    if not (EMAIL_RE.match(contact) or PHONE_RE.match(contact)):
        return "聯絡方式須為有效郵箱或電話號碼"
    return None