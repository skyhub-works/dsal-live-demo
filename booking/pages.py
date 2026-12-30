"""頁面路由：Jinja 服務端渲染 + 原生 JS 增強（設計決策 2）"""
from flask import Blueprint, abort, render_template

from .db import get_db
from .routes import service_to_dict

bp = Blueprint("pages", __name__)


@bp.get("/")
def index():
    return render_template("index.html", page="list")


@bp.get("/services/<int:sid>")
def detail(sid):
    row = get_db().execute("SELECT * FROM services WHERE id=?", (sid,)).fetchone()
    if row is None:
        abort(404)
    service = service_to_dict(row)
    recs = [service_to_dict(r) for r in get_db().execute(
        "SELECT * FROM services WHERE cat=? AND id!=? ORDER BY date LIMIT 3",
        (service["cat"], sid)).fetchall()]
    return render_template("detail.html", page="detail", s=service, recs=recs)


@bp.get("/bookings")
def bookings():
    return render_template("bookings.html", page="bookings")


@bp.get("/about")
def about():
    return render_template("about.html", page="about")