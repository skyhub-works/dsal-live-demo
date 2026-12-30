# 澳門公共服務預約・mini-booking

教學演示迷你站：Flask + SQLite + Jinja + 原生 JS，無重依賴。參照 `prototype/index.html` 的視覺與交互，預約規則由伺服器端真實執行。

## 功能

- 服務列表：卡片（獨立代表圖/類型徽章/標題/機構/日期/名額進度條/剩餘名額/費用/預約 CTA/詳情入口）
- 即時搜索（標題/機構/描述）+ 類型 pill 篩選 + 排序（日期/剩餘名額/名稱）；無結果空態提示
- 服務詳情：整圖 letterbox 不裁切、多段介紹、議程時間線、機構/聯絡/費用/截止/名額、同類型推薦
- 預約 POST：姓名+聯絡校驗（400）、滿額拒絕（409）、截止拒絕（409，系統當前日期判定）、成功 registered+1
- 我的預約：localStorage 持久化、取消 registered−1、undo 復原 +1
- 導航：服務列表／我的預約／關於（我的預約常駐）

## 環境要求

- Python 3.12+（開發驗證於 3.12.10）
- 運行時依賴僅 Flask；測試依賴 pytest（開發）

## 快速開始（Windows PowerShell）

```powershell
# 1. 虛擬環境（若已存在 .venv 可跳過）
python -m venv .venv

# 2. 安裝依賴（執行策略禁止 Activate.ps1 時，直接用 venv 內 python 絕對路徑）
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 3. 啟動（監聽 5001）
.\.venv\Scripts\python.exe app.py
# 瀏覽器打開 http://127.0.0.1:5001
```

其他平台：`source .venv/bin/activate` 後 `pip install -r requirements.txt`、`python app.py`。

## 測試

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest
```

覆蓋：正常預約 +1、滿額拒絕、截止拒絕（monkeypatch 固定日期 2027-01-01/2027-01-20 保證可復现）、表單校驗、取消/復原、詳情 404。

## 結構

```
app.py               入口（5001）
booking/             Flask 應用包（工廠/db/schema/API/頁面/規則）
templates/           Jinja 模板（base/index/detail/bookings/about）
static/css|js|img    樣式/交互/脫敏真實照片（復用原型 img/）
tests/               pytest（conftest 隔離臨時 SQLite + 固定日期）
docs/openspec/       OpenSpec 規格與 change 產物
prototype/           教學原型（視覺/交互參考）
```

## 說明與限制

- 種子數據與原型 SEED 一致（脫敏），年份平移至 2027 以保證當前時間可演示；月/日與偏移保持原型樣式。
- SQLite 位於 `instance/`（gitignore）；schema 版本（`user_version`）不匹配時自動重建，演示數據可丟棄。
- 單瀏覽器演示假設：我的預約存於本瀏覽器 localStorage；名額以伺服器為準。多 actor 並發下 undo 不復核 cap（見 design.md 風險）。
- 截止判定入口 `booking/booking.py::current_date()`，測試以 monkeypatch 固定。
- 狀態徽章（報名中/即將滿額/已滿）、深色模式、賬號體系不在本次範圍。