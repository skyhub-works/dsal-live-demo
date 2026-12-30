"""預約 API 行為測試：正常/滿額/截止/校驗/取消/復原/詳情（日期 monkeypatch 可復現）"""
from datetime import date


def get_service(client, sid):
    return client.get(f"/api/services/{sid}").get_json()


def test_booking_success_increments(client, fixed_date):
    before = get_service(client, 1)["reg"]
    r = client.post("/api/bookings", json={
        "service_id": 1, "name": "陳大文", "contact": "chan@example.mo"})
    assert r.status_code == 201
    assert r.get_json()["booking"]["status"] == "active"
    assert get_service(client, 1)["reg"] == before + 1


def test_booking_full_rejected(client, fixed_date):
    before = get_service(client, 3)["reg"]  # 種子 reg==cap==400
    r = client.post("/api/bookings", json={
        "service_id": 3, "name": "陳大文", "contact": "chan@example.mo"})
    assert r.status_code == 409
    assert r.get_json()["reason"] == "full"
    assert get_service(client, 3)["reg"] == before


def test_booking_deadline_rejected(client, monkeypatch):
    monkeypatch.setattr("booking.booking.current_date", lambda: date(2027, 1, 20))
    before = get_service(client, 1)["reg"]  # deadline 2027-01-08
    r = client.post("/api/bookings", json={
        "service_id": 1, "name": "陳大文", "contact": "chan@example.mo"})
    assert r.status_code == 409
    assert r.get_json()["reason"] == "deadline"
    assert get_service(client, 1)["reg"] == before


def test_booking_validation(client, fixed_date):
    r = client.post("/api/bookings", json={
        "service_id": 1, "name": "", "contact": "chan@example.mo"})
    assert r.status_code == 400
    r = client.post("/api/bookings", json={
        "service_id": 1, "name": "陳大文", "contact": "not-a-contact"})
    assert r.status_code == 400


def test_cancel_and_restore(client, fixed_date):
    before = get_service(client, 1)["reg"]
    bid = client.post("/api/bookings", json={
        "service_id": 1, "name": "陳大文", "contact": "chan@example.mo"
    }).get_json()["booking"]["id"]
    assert client.post(f"/api/bookings/{bid}/cancel").status_code == 200
    assert get_service(client, 1)["reg"] == before
    assert client.get(f"/api/bookings/{bid}").get_json()["status"] == "cancelled"
    assert client.post(f"/api/bookings/{bid}/restore").status_code == 200
    assert get_service(client, 1)["reg"] == before + 1
    assert client.get(f"/api/bookings/{bid}").get_json()["status"] == "active"


def test_service_detail_and_404(client):
    r = client.get("/api/services/1")
    assert r.status_code == 200
    body = r.get_json()
    assert body["title"]
    assert isinstance(body["agenda"], list) and isinstance(body["desc"], list)
    assert client.get("/api/services/999").status_code == 404


def test_booking_bad_payload(client, fixed_date):
    """非對象/非字符串輸入走 400，不觸發 500"""
    assert client.post("/api/bookings", json=[1, 2]).status_code == 400
    assert client.post("/api/bookings", json={
        "service_id": 1, "name": 123, "contact": "chan@example.mo"}).status_code == 400
    assert client.post("/api/bookings", json={
        "service_id": True, "name": "陳大文", "contact": "chan@example.mo"}).status_code == 404


def test_list_badge_display(client):
    """展示斷言：badge 三檔閾值 + 剩餘=cap−reg（list-card-badge delta spec）"""
    from booking.routes import badge_for
    rows = client.get("/api/services").get_json()
    expect = {1: "open", 2: "almost_full", 3: "full",
              4: "almost_full", 5: "open", 6: "almost_full"}
    for r in rows:
        assert r["badge"] == expect[r["id"]]
        assert r["cap"] - r["reg"] >= 0
    # 閾值邊界：>=0.8 即將滿額；>=cap 已滿
    assert badge_for(80, 100) == "almost_full"
    assert badge_for(79, 100) == "open"
    assert badge_for(100, 100) == "full"
    assert badge_for(0, 0) == "full"


def test_booking_state_guards(client, fixed_date):
    """booking 404、重複 cancel 409、active restore 409"""
    assert client.get("/api/bookings/999").status_code == 404
    bid = client.post("/api/bookings", json={
        "service_id": 1, "name": "陳大文", "contact": "chan@example.mo"
    }).get_json()["booking"]["id"]
    assert client.post(f"/api/bookings/{bid}/cancel").status_code == 200
    assert client.post(f"/api/bookings/{bid}/cancel").status_code == 409
    assert client.post(f"/api/bookings/{bid}/restore").status_code == 200
    assert client.post(f"/api/bookings/{bid}/restore").status_code == 409