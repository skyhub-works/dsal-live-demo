# Proposal

## Why

现有 `prototype/index.html` 是纯前端教学原型：服务数据硬编码在 JS 中，预约仅存于 localStorage，名额与截止规则只在前端模拟，无法作为可验收的真实应用。本次将其演进为带真实后端与服务器端预约规则的可运行迷你站，供教学演示与验收使用。

## What Changes

- 新增 Flask + SQLite 后端：`services` 表（6 条与原型一致的脱敏种子数据，含介绍/议程/标签等完整字段）、`bookings` 表；入口改为 `app.py`，监听 5001（取代现有骨架 `run.py`:5000 入口）
- 新增 Jinja + 原生 JS 前端视图：服务列表（卡片：独立代表图、类型徽章、标题、机构、日期、名额进度条、剩余名额、费用、预约 CTA、详情入口）、服务详情（整图 letterbox、多段介绍、议程时间线、机构/联络/费用/截止/名额、同类型推荐、预约 CTA）、我的预约、关于
- 搜索（标题/机构/描述）+ 类型 pill 筛选 + 排序（日期/剩余名额/名称）即时生效；无结果时显示空态提示
- 新增预约 POST：姓名 + 联络校验；名额满拒绝；截止后拒绝（以系统当前日期判定）；成功 `registered+1`；拒绝态明确提示
- 我的预约：localStorage 持久化；取消预约可 undo 复原；取消后 `registered−1`（名额回退），undo 后回补
- 导航含 服务列表／我的预约／关于，我的预约入口常驻
- UI 遵循原型硬性要求：civic petrol/amber/jade/coral 色板、衬线标题 + Noto Sans TC 正文、sticky 毛玻璃导航 + logo、hero 真实照片 + 多段渐变 + 内嵌搜索、pill 筛选、hover 抬升卡片、每服务独立代表图（`static/img` 复用原型 `img/`）、详情整图不裁切、抽屉/弹窗过渡动效、toast 反馈、自定义滚动条、移动端单列、可读对比度
- 新增 pytest 测试 ≥3 条（正常预约/满额拒绝/截止拒绝，monkeypatch 固定日期保证可复现）；附 README 运行说明
- 非目标（本次不做）：状态徽章（报名中/即将满额/已满）、深色模式切换、账号/登录体系、重依赖

## Capabilities

### New Capabilities

- `service-catalog`: 服务目录的浏览行为——列表卡片信息、搜索/筛选/排序即时生效、详情展示（整图、多段介绍、议程、元信息、同类型推荐）、空态提示
- `booking-management`: 预约生命周期——创建校验与满额/截止拒绝、名额联动（+1/−1/undo 回补）、我的预约持久化与取消复原
- `site-presentation`: 站点外壳与呈现——导航结构与常驻入口、色板/字体/hero/卡片/动效/toast/滚动条/响应式/对比度等视觉交互行为

### Modified Capabilities

（无现有 capability，留空）

## Impact

- 代码：演进 `app/` 包（db/schema/routes），新增 `app.py` 入口、`templates/`、`static/`（css/js/img）；移除 `run.py` 旧入口
- API：扩展 `/api/services`，新增服务详情、预约创建、取消、复原接口；页面路由承载列表/详情/我的预约/关于
- 依赖：运行时仅 Flask（已装）；开发依赖新增 pytest
- 数据：`instance/` 下 SQLite 文件（已 gitignore）；种子数据与原型 SEED 对齐并补充 desc/agenda/tags 字段
- 测试：新增 `tests/`；验收命令 `python app.py`（5001）与 `pytest`