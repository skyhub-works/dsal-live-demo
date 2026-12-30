"""API 路由：健康檢查、服務目錄、預約生命周期（規則見 booking.py）"""
import json
from datetime import date

from flask import Blueprint, jsonify, request

from . import booking
from .db import get_db

bp = Blueprint("api", __name__, url_prefix="/api")


def badge_for(reg, cap):
    """狀態徽章三檔閾值（展示層，見 list-card-badge delta spec）"""
    if reg >= cap:
        return "full"
    if cap > 0 and reg / cap >= 0.8:
        return "almost_full"
    return "open"


def service_to_dict(row):
    """sqlite Row → dict，JSON 字符串字段解析為列表"""
    d = dict(row)
    for key in ("desc", "agenda", "tags"):
        d[key] = json.loads(d[key])
    d["badge"] = badge_for(d["reg"], d["cap"])
    return d


@bp.get("/health")
def health():
    return jsonify(status="ok", service="mini-booking")


@bp.get("/services")
def list_services():
    rows = get_db().execute(
        "SELECT * FROM services ORDER BY date"
    ).fetchall()
    return jsonify([service_to_dict(r) for r in rows])


@bp.get("/services/<int:sid>")
def service_detail(sid):
    row = get_db().execute("SELECT * FROM services WHERE id=?", (sid,)).fetchone()
    if row is None:
        return jsonify(error="服務不存在", reason="not_found"), 404
    return jsonify(service_to_dict(row))


@bp.post("/bookings")
def create_booking():
    """校驗 → 截止 → 滿額（條件 UPDATE 原子 +1）→ 建立預約"""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="請求體須為 JSON 對象", reason="validation"), 400
    name = data.get("name")
    contact = data.get("contact")
    name = name.strip() if isinstance(name, str) else ""
    contact = contact.strip() if isinstance(contact, str) else ""
    err = booking.validate_payload(name, contact)
    if err:
        return jsonify(error=err, reason="validation"), 400
    db = get_db()
    sid = data.get("service_id")
    if isinstance(sid, bool) or not isinstance(sid, int):
        return jsonify(error="服務不存在", reason="not_found"), 404
    row = db.execute("SELECT * FROM services WHERE id=?", (sid,)).fetchone()
    if row is None:
        return jsonify(error="服務不存在", reason="not_found"), 404
    if booking.current_date() > date.fromisoformat(row["deadline"]):
        return jsonify(error="已過截止，無法預約", reason="deadline"), 409
    cur = db.execute("UPDATE services SET reg=reg+1 WHERE id=? AND reg<cap", (sid,))
    if cur.rowcount == 0:
        return jsonify(error="名額已滿", reason="full"), 409
    cur = db.execute(
        "INSERT INTO bookings (service_id, name, contact, status)"
        " VALUES (?, ?, ?, 'active')", (sid, name, contact))
    db.commit()
    return jsonify(booking=get_booking_row(db, cur.lastrowid)), 201


def get_booking_row(db, bid):
    return dict(db.execute("SELECT * FROM bookings WHERE id=?", (bid,)).fetchone())


@bp.get("/bookings/<int:bid>")
def get_booking(bid):
    row = get_db().execute("SELECT * FROM bookings WHERE id=?", (bid,)).fetchone()
    if row is None:
        return jsonify(error="預約不存在", reason="not_found"), 404
    return jsonify(dict(row))


@bp.post("/bookings/<int:bid>/cancel")
def cancel_booking(bid):
    """取消：status→cancelled，名額 −1"""
    db = get_db()
    b = db.execute("SELECT * FROM bookings WHERE id=?", (bid,)).fetchone()
    if b is None:
        return jsonify(error="預約不存在", reason="not_found"), 404
    if b["status"] != "active":
        return jsonify(error="預約非有效狀態", reason="invalid_state"), 409
    cur = db.execute(
        "UPDATE bookings SET status='cancelled' WHERE id=? AND status='active'", (bid,))
    if cur.rowcount == 0:  # 條件 UPDATE 防檢查-更新競態
        return jsonify(error="預約非有效狀態", reason="invalid_state"), 409
    db.execute("UPDATE services SET reg=reg-1 WHERE id=? AND reg>0", (b["service_id"],))
    db.commit()
    return jsonify(booking=get_booking_row(db, bid))


@bp.post("/bookings/<int:bid>/restore")
def restore_booking(bid):
    """undo 復原：僅 cancelled 可復原，名額 +1（spec 字面，單 actor 假設）"""
    db = get_db()
    b = db.execute("SELECT * FROM bookings WHERE id=?", (bid,)).fetchone()
    if b is None:
        return jsonify(error="預約不存在", reason="not_found"), 404
    if b["status"] != "cancelled":
        return jsonify(error="預約非已取消狀態", reason="invalid_state"), 409
    cur = db.execute(
        "UPDATE bookings SET status='active' WHERE id=? AND status='cancelled'", (bid,))
    if cur.rowcount == 0:  # 條件 UPDATE 防檢查-更新競態
        return jsonify(error="預約非已取消狀態", reason="invalid_state"), 409
    db.execute("UPDATE services SET reg=reg+1 WHERE id=?", (b["service_id"],))
    db.commit()
    return jsonify(booking=get_booking_row(db, bid))