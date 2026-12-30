---
change: mini-booking
design-doc: docs/openspec/changes/mini-booking/design.md
base-ref: 4b825dc642cb6eb9a060e54bf8d69288fbee4904
archived-with: 2026-12-30-mini-booking
---
<!-- comet-task-authority: docs/openspec/changes/mini-booking/tasks.md -->

# Plan — mini-booking

配置：autonomous + tdd + standard。后端行为先 RED 后 GREEN；前端以浏览器抽查验证。设计依据 design.md（方案 A），行为契约以 specs 为准。

## 1. 重构与数据层

<!-- comet-task-ref:9ab1d254-60ac-45c3-9665-889d1142b7b1 -->
- 1.1 `app/` 重命名 `booking/`；新增 `app.py`（`from booking import create_app`，`app.run(host=127.0.0.1, port=5001)`）；删除 `run.py`。验证：启动后 GET /api/health=ok。
<!-- comet-task-ref:eca9b05e-df55-403b-906b-9581476bb58b -->
- 1.2 schema v2：services 增 desc/agenda/tags（TEXT，JSON 字符串）；bookings 增 status（active/cancelled）；`PRAGMA user_version=2`；db 初始化检测版本不匹配即重建；种子补全原型 SEED 的 desc/agenda/tags。验证：旧 DB 自动重建，/api/services 6 条全字段。
<!-- comet-task-ref:df215af7-0447-4067-89d5-e2f3b52d30c8 -->
- 1.3 复制 prototype/img/*.jpg → static/img/。验证：/static/img/s1.jpg 200。

## 2. 后端 API（TDD：先测试 RED，再实现 GREEN）

<!-- comet-task-ref:42da6740-c09f-4181-9174-88bc88c31756 -->
- 2.1 tests 先行：正常 201+reg+1；满额 409 不变；截止 409（monkeypatch `booking.booking.current_date`）；姓名/联络缺失与格式 400。实现 `booking/booking.py`（current_date、校验、条件 UPDATE 原子 +1）+ POST /api/bookings。失败路径：rowcount=0→409 full；日期>deadline→409 deadline；校验先于名额变更。
<!-- comet-task-ref:afe9b4e1-7102-49d2-930b-a586654c4b6b -->
- 2.2 tests：cancel −1、restore +1（仅 cancelled）、GET 单条。实现 cancel/restore 端点；restore 按 spec 字面不复核 cap（单 actor 假设，design 已注明）。
<!-- comet-task-ref:ca1cd343-4ba8-4dde-88ab-7216f68142ba -->
- 2.3 tests：详情 200 全字段、404。实现 GET /api/services/<id>。

## 3. 前端（浏览器验证）

<!-- comet-task-ref:4c046c21-08ea-49b1-a1a9-b4ffb90b65ef -->
- 3.1 base.html + style.css：sticky 毛玻璃导航+logo、三入口常驻、色板/字体、hero、滚动条、响应式。验证：浏览器各页+移动视口。
<!-- comet-task-ref:031e7884-3e9f-4030-9d0c-f3d10eb1b7e0 -->
- 3.2 index.html + main.js：卡片全要素、即时搜索/pill/排序、空态。验证：浏览器即时刷新与空态。
<!-- comet-task-ref:2f5b50ba-6e4d-4ba7-8c23-711c0cb84080 -->
- 3.3 detail.html：letterbox 整图、多段介绍、议程时间线、元信息、同类型推荐、CTA。验证：浏览器要素与跳转。
<!-- comet-task-ref:c53623a0-fa7f-4453-a23c-000475975a33 -->
- 3.4 预约弹窗过渡 + toast + bookings.html（localStorage、取消 undo、名额回退）+ about.html。验证：浏览器全交互。

## 4. 文档与集成

<!-- comet-task-ref:65d026dc-7b93-4db1-bbed-f3402a9ace45 -->
- 4.1 README：venv/依赖/app.py 5001/pytest 说明。验证：按文档命令复现。
<!-- comet-task-ref:b345793a-573b-4cfd-acdb-31d7527504cf -->
- 4.2 集成：app.py 5001 启动、pytest 全绿、浏览器全链路抽查。

## 风险与回退

- 名额竞态：条件 UPDATE 单事务；失败返回 409 不脏写。
- 日期可复现：current_date 单一入口，测试 monkeypatch。
- schema 重建仅丢弃演示种子；回退=恢复旧包名与 run.py（无外部依赖变化）。
- 审查：standard，Verify 唯一最终集成审查（独立 CodeReview）。
