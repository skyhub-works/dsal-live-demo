"""mini-booking 應用工廠（Flask + SQLite 最小骨架）"""
from pathlib import Path

from flask import Flask

from . import db, pages, routes


def create_app(test_config=None):
    root = Path(__file__).resolve().parent.parent
    app = Flask(
        __name__,
        instance_relative_config=True,
        static_folder=str(root / "static"),
        template_folder=str(root / "templates"),
    )
    app.config.from_mapping(
        DATABASE=str(Path(app.instance_path) / "mini_booking.sqlite3"),
    )
    if test_config is not None:
        app.config.from_mapping(test_config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    db.init_app(app)

    # 首次啟動或 schema 版本升級時自動建庫/重建（種子與 prototype SEED 一致）
    with app.app_context():
        db.ensure_db()

    app.register_blueprint(routes.bp)
    app.register_blueprint(pages.bp)
    return app