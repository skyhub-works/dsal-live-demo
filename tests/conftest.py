"""pytest 共用 fixture：隔離臨時 SQLite，固定日期保證可復現"""
from datetime import date

import pytest

from booking import create_app


@pytest.fixture()
def app(tmp_path):
    app = create_app({"DATABASE": str(tmp_path / "test.sqlite3"), "TESTING": True})
    yield app


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def fixed_date(monkeypatch):
    """monkeypatch 截止判定入口，固定為 2027-01-01（所有種子截止之前）"""
    monkeypatch.setattr("booking.booking.current_date", lambda: date(2027, 1, 1))
    return date(2027, 1, 1)