-- mini-booking schema v3（種子與 prototype/index.html SEED 一致，脫敏教學數據）
-- 年份平移至 2027（原型為 2026-01，用戶批准）：月/日與相對偏移保持原型樣式，保證當前時間可演示
-- desc/agenda/tags 以 JSON 字符串儲存；user_version 標記 schema 版本
DROP TABLE IF EXISTS bookings;
DROP TABLE IF EXISTS services;

CREATE TABLE services (
  id       INTEGER PRIMARY KEY,
  title    TEXT NOT NULL,
  org      TEXT NOT NULL,
  cat      TEXT NOT NULL,
  date     TEXT NOT NULL,
  deadline TEXT NOT NULL,
  cap      INTEGER NOT NULL,
  reg      INTEGER NOT NULL DEFAULT 0,
  fee      TEXT NOT NULL DEFAULT '免費',
  img      TEXT,
  contact  TEXT,
  desc     TEXT NOT NULL DEFAULT '[]',
  agenda   TEXT NOT NULL DEFAULT '[]',
  tags     TEXT NOT NULL DEFAULT '[]'
);

CREATE TABLE bookings (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  service_id INTEGER NOT NULL REFERENCES services(id),
  name       TEXT NOT NULL,
  contact    TEXT NOT NULL,
  status     TEXT NOT NULL DEFAULT 'active',  -- active | cancelled
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

INSERT INTO services (id, title, org, cat, date, deadline, cap, reg, fee, img, contact, desc, agenda, tags) VALUES
  (1, 'AI 與公共服務應用講座', '勞工事務局就業中心', '職業培訓', '2027-01-10', '2027-01-08', 200, 156, '免費', 'img/s1.jpg', 'job@example.mo',
   '["邀請資訊部門與社會學者對談，探討人工智能在就業、隱私與公共治理的機遇與挑戰。","涵蓋機器學習基礎、算法偏見與智慧城市應用案例，設現場問答。"]',
   '["14:00 簽到","14:30 主題演講","15:30 圓桌討論","16:30 Q&A"]',
   '["AI","公共服務","培訓"]'),
  (2, '旅遊酒店業就業配對博覽', '旅遊從業員培訓基地', '就業服務', '2027-01-18', '2027-01-15', 300, 268, '免費', 'img/s2.jpg', 'tour@example.mo',
   '["本地酒店、旅行社與會展企業設展位，提供實習與全職職位對接。","設履歷診斷與模擬面試工作坊，協助求職者提升技巧。"]',
   '["10:00 開幕","10:30 企業展位對接","13:00 履歷工作坊","15:00 模擬面試"]',
   '["就業","旅遊","酒店"]'),
  (3, '社區籃球友誼賽', '社區服務中心', '體育健康', '2027-01-20', '2027-01-18', 400, 400, 'MOP 10', 'img/s3.jpg', 'community@example.mo',
   '["主場迎戰友區代表隊，設男子組與女子組賽事。","中場設啦啦隊與觀眾互動，歡迎市民入場支持。"]',
   '["15:00 熱身","15:30 上半場","16:30 中場表演","17:00 下半場"]',
   '["籃球","社區","友誼"]'),
  (4, '廚藝培訓成果展示日', '旅遊從業員培訓基地', '文康活動', '2027-01-28', '2027-01-25', 80, 74, 'MOP 30', 'img/s4.jpg', 'tour@example.mo',
   '["實習廚房學員現場烹調拿手菜式，涵蓋中葡 fusion 與本地特色菜。","設品嚐環節與評審交流，門票含品嚐份額。"]',
   '["11:00 現場烹飪演示","12:00 成果品嚐","13:00 評審交流","14:00 頒獎"]',
   '["廚藝","展示","品嚐"]'),
  (5, '服務設計思維培訓', '職業培訓中心', '職業培訓', '2027-01-25', '2027-01-23', 120, 87, '免費', 'img/s5.jpg', 'train@example.mo',
   '["介紹設計思維五階段，以本地公共服務案例拆解。","設小組練習，即場運用方法解決真實問題。"]',
   '["14:00 方法論講解","15:00 案例拆解","15:45 小組練習","16:30 分享"]',
   '["設計","創新","方法論"]'),
  (6, '青少年 STEM 機器人工作坊', '職業培訓中心', '社區活動', '2027-01-22', '2027-01-19', 40, 38, 'MOP 50', 'img/s6.jpg', 'train@example.mo',
   '["從零組裝入門級機械臂，學習伺服馬達控制與基礎編程。","名額有限採小組制，每組獲配一套零件與工具。"]',
   '["14:00 講解原理","14:30 分組組裝","16:00 編程調試","17:00 成果展示"]',
   '["機器人","動手","STEM"]');

PRAGMA user_version = 3;