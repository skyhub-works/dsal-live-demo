"""mini-booking 入口：python app.py（監聽 5001）"""
import os

from booking import create_app

app = create_app()

if __name__ == "__main__":
    # debug 預設關閉（演示/局域網安全）；開發時 FLASK_DEBUG=1 開啟
    app.run(host="127.0.0.1", port=5001, debug=os.environ.get("FLASK_DEBUG") == "1")