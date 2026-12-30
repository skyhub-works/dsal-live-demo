---
comet_change: mini-booking
role: technical-design
canonical_spec: openspec
archived-with: 2026-12-30-mini-booking
status: final
---

# Design

## Context

现有骨架为 `app/` 包（Flask 工厂 + sqlite3 + `/api/health`、`/api/services`）与 `run.py`:5000 入口；`.venv` 已装 Flask 3.1.3。原型 `prototype/index.html` 提供完整视觉/交互参考与 6 条 SEED 数据（含 desc/agenda/tags）。动机见 proposal.md；行为契约见 specs/。约束：仅 Flask 运行时依赖、原生 JS、Jinja 模板、SQLite；验收 `python app.py` 监听 5001、pytest 绿。

## Goals / Non-Goals

**Goals:**
- 服务器端真实预约规则（校验/满额/截止/名额联动），前后端名额一致
- 复刻原型视觉与交互（色板/字体/hero/卡片/动效/toast/响应式）
- 可复现测试（monkeypatch 固定日期）与可读、可维护代码

**Non-Goals:**
- 账号/鉴权、多浏览器同步、深色模式、状态徽章、ORM/重依赖、生产部署

## Decisions

1. **包重命名 `app/` → `booking/`，入口 `app.py`**
   理由：根目录 `app.py` 与 `app/` 包同名会产生导入歧义（包优先于模块，虽可运行但易误导维护者）。重命名后 `app.py` 仅作入口：`from booking import create_app`。备选「保留 app/ 包」被弃：命名冲突隐患。
2. **Jinja 服务端渲染页面 + 原生 JS 增强**
   页面路由：`/`（列表+hero）、`/services/<id>`（详情）、`/bookings`（我的预约）、`/about`。共享 `base.html`（sticky 毛玻璃导航+logo+toast 容器+预约弹窗骨架）。备选「纯 SPA」被弃：需求指定 Jinja，且首屏更简单。
3. **API 面**
   - `GET /api/services`：全量字段（含 desc/agenda/tags），供客户端即时搜索/筛选/排序
   - `GET /api/services/<id>`：详情
   - `POST /api/bookings`：{service_id,name,contact} → 201 预约信息；400 校验失败；409 满额/截止（body 含 reason 与中文提示）
   - `GET /api/bookings/<id>`：单条预约（我的预约页核对状态）
   - `POST /api/bookings/<id>/cancel`、`POST /api/bookings/<id>/restore`：显式动作端点，语义清晰、便于 undo。备选 DELETE+POST 被弃：restore 需独立语义。
4. **搜索/筛选/排序在客户端完成**
   数据仅 6 条，一次拉取后本地即时计算，满足「即时生效」且零往返。备选服务端查询参数被弃：规模不需要。
5. **名额原子联动**
   预约：`UPDATE services SET reg=reg+1 WHERE id=? AND reg<cap`，rowcount=0 → 满额拒绝；取消：`reg=reg−1 WHERE reg>0`；restore：仅校验 `status==cancelled`，成功 +1（按 spec 字面实现，不附加 cap/截止复核）；容量一致性依赖单浏览器演示假设，见 Risks。单事务内完成，避免竞态。
6. **截止判定与可测试性**
   `booking/booking.py` 内单一 `current_date()` 返回 `date.today()`；规则 `current_date() > deadline` → 拒绝。测试 monkeypatch 该函数固定日期，保证可复现。
7. **我的预约持久化**
   localStorage 键 `mbBookings` 存预约 id+快照（标题/图/日期）；状态以服务器为准（进入页面时按 id 拉取核对）。取消/undo 成功后同步本地状态。单浏览器演示假设，见 Risks。
8. **数据与迁移**
   `schema.sql` 扩展：services 增加 desc/agenda/tags（TEXT，JSON 字符串）；bookings 增加 status（active/cancelled）。`PRAGMA user_version` 标记 schema 版本，不匹配时重建（演示种子数据可丢弃）。旧骨架 instance DB 通过版本机制自动重建。
9. **静态资源**
   复制 `prototype/img/*.jpg` → `static/img/`；hero 用 s1.jpg；详情 letterbox 用 `object-fit: contain` + 背景填充。CSS/JS 从原型提炼为 `static/css/style.css`、`static/js/main.js`，保留色板变量与动效。字体沿用 Google Fonts Noto Serif TC/Noto Sans TC，离线时回退系统 serif/sans。
10. **测试与依赖**
    `tests/` 用 Flask test_client + 临时 SQLite（test_config 覆盖 DATABASE）；≥3 条核心（正常/满额/截止）+ 校验、cancel/restore 回归。pytest仅开发依赖：新增 `requirements-dev.txt`，运行时 requirements.txt 保持仅 Flask。

## Risks / Trade-offs

- [localStorage 与服务器状态跨浏览器漂移] → 演示单浏览器假设；名额以服务器为准，我的预约仅展示本浏览器 id
- [多 actor 下 undo 可能超 cap] → 单 actor 演示假设；条件 UPDATE 保护创建路径；README 与本文件注明限制
- [Google Fonts 离线不可达] → 字体回退栈保证可读
- [SQLite 多进程并发写] → 单进程演示 + 条件 UPDATE 原子联动；不引入锁服务
- [客户端缓存列表与名额实时性] → 预约/取消/undo 成功后刷新本地列表数据

## 测试策略

- pytest + Flask test_client；`create_app(test_config={"DATABASE": tmp})` 隔离临时 SQLite
- 核心三用例：正常预约 201 且 reg+1；满额 409 且 reg 不变；截止 409（monkeypatch `booking.booking.current_date` 固定日期，保证可复现）
- 回归：姓名/联络校验 400；cancel −1；restore +1；详情 404
- 前端交互（即时搜索/筛选/排序、空态、letterbox、toast、undo、移动端单列）于 Build/Verify 以浏览器抽查验证
- 开发依赖 pytest 置于 requirements-dev.txt，运行时仅 Flask

## Migration Plan

1. 重命名 `app/` → `booking/`，删除 `run.py`，新增 `app.py`（5001）
2. schema 版本升级自动重建 instance DB（种子数据可丢弃，无生产数据）
3. 回滚：恢复 run.py 与旧包名即可（无外部依赖变更）
