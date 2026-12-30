# Brainstorm Summary — mini-booking（Design 候选）

状态：候选（待 Design Wait 用户确认）。已确认事实来自 Open 批准的 proposal/specs/tasks。

## 目标与约束（已确认）

把原型演进为可运行迷你站：Flask+SQLite+Jinja+原生JS，仅 Flask 运行时依赖；app.py 监听 5001；pytest≥3（monkeypatch 固定日期）；复刻原型视觉/交互；状态徽章/深色模式/账号不做。

## 方案比较

- **A（选定）Jinja 多页 + 客户端即时交互**：`/`、`/services/<id>`、`/bookings`、`/about` 服务端渲染；搜索/筛选/排序在客户端对全量 6 条数据即时计算。理由：需求指定 Jinja；数据量小，零往返满足「即时生效」；首屏与 SEO 简单。
- **B 纯 SPA + JSON API**：交互集中但违背 Jinja 要求、首屏复杂 → 弃。
- **C 服务端搜索/筛选/排序**：每次输入往返、实现更重，6 条数据无收益 → 弃。

## 关键决策（候选）

1. `app/` 重命名 `booking/`，`app.py` 仅作入口（避免同名导入歧义）；删除 run.py。
2. API：GET /api/services（全字段）、GET /api/services/<id>、POST /api/bookings（400 校验/409 满额/409 截止）、GET /api/bookings/<id>、POST .../cancel、POST .../restore。
3. 名额原子联动：条件 UPDATE（reg<cap 才 +1；reg>0 才 −1），单事务。
4. 截止：`booking/booking.py::current_date()` 单一入口，`> deadline` 拒绝；测试 monkeypatch。
5. **undo 语义按 spec 字面实现**：restore 仅校验 status==cancelled，成功 +1；不再附加 cap/截止复核（初稿曾加复核，与 spec「undo 复原」场景冲突，修正）。容量一致性依赖单浏览器演示假设，列为已知限制。
6. localStorage `mbBookings` 存 id+快照；状态以服务器核对为准。
7. schema `user_version=2`，不匹配自动重建（演示种子可丢弃）。
8. 静态资源：prototype/img → static/img；letterbox 用 object-fit:contain；字体 Google Fonts + 回退栈。
9. pytest 仅开发依赖（requirements-dev.txt）。

## 风险与缓解

- 跨浏览器 localStorage 漂移 → 单浏览器假设，名额以服务器为准
- 多 actor 下 undo 可能超 cap → 演示单 actor；条件 UPDATE 保护创建路径；文档注明限制
- 字体离线 → 回退栈
- 并发写 → 单进程演示 + 原子 UPDATE

## 测试策略

Flask test_client + tmp SQLite（test_config 覆盖 DATABASE）；核心三用例（正常 +1/满额 409/截止 409，monkeypatch 日期）+ 校验 400 + cancel/restore 回归 + 详情 404。前端交互以浏览器抽查验证（Build/Verify）。

## Spec Patch

无。行为契约以 Open 批准 specs 为准。