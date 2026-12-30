# Tasks

## 1. 重构与数据层

- [x] 1.1 重命名 `app/` → `booking/`、删除 `run.py`、新增 `app.py` 入口（监听 5001）；验证：`python app.py` 启动后 `GET /api/health` 返回 ok <!-- comet-task:9ab1d254-60ac-45c3-9665-889d1142b7b1 -->
- [x] 1.2 扩展 `booking/schema.sql`（services 增加 desc/agenda/tags，bookings 增加 status，`PRAGMA user_version=3`）与 db 版本不匹配自动重建逻辑；验证：旧 instance DB 自动重建，`GET /api/services` 返回 6 条含完整字段 <!-- comet-task:eca9b05e-df55-403b-906b-9581476bb58b -->
- [x] 1.3 复制 `prototype/img/*.jpg` → `static/img/`；验证：6 张图存在且 `/static/img/s1.jpg` 可访问 <!-- comet-task:df215af7-0447-4067-89d5-e2f3b52d30c8 -->

## 2. 预约后端 API

- [x] 2.1 实现 `POST /api/bookings`（姓名/联络校验、满额 409、截止 409、`current_date()` 可 monkeypatch、条件 UPDATE 原子 +1）；验证：pytest 正常/满额/截止/校验用例绿 <!-- comet-task:42da6740-c09f-4181-9174-88bc88c31756 -->
- [x] 2.2 实现 `GET /api/bookings/<id>`、`POST .../cancel`（−1）、`POST .../restore`（+1，仅 cancelled，spec 字面不复核 cap）；验证：pytest cancel/restore 回归用例绿 <!-- comet-task:afe9b4e1-7102-49d2-930b-a586654c4b6b -->
- [x] 2.3 实现 `GET /api/services/<id>` 详情接口（不存在 404）；验证：pytest 详情用例绿 <!-- comet-task:ca1cd343-4ba8-4dde-88ab-7216f68142ba -->

## 3. 前端页面与交互

- [x] 3.1 `templates/base.html` + `static/css/style.css`：sticky 毛玻璃导航+logo、三入口且我的预约常驻、色板/衬线标题+Noto Sans TC、hero 真实照片+多段渐变+内嵌搜索、自定义滚动条、移动端单列；验证：浏览器检查各页导航与视觉要素、移动视口单列 <!-- comet-task:4c046c21-08ea-49b1-a1a9-b4ffb90b65ef -->
- [x] 3.2 列表页 `index.html` + `static/js/main.js`：卡片全要素、搜索/类型 pill/排序即时生效、空态提示；验证：浏览器输入关键词与切换 pill/排序即时刷新，无结果显示空态 <!-- comet-task:031e7884-3e9f-4030-9d0c-f3d10eb1b7e0 -->
- [x] 3.3 详情页 `detail.html`：letterbox 整图不裁切、多段介绍、议程时间线、机构/联络/费用/截止/名额、同类型推荐、预约 CTA；验证：浏览器检查要素完整、推荐可跳转 <!-- comet-task:2f5b50ba-6e4d-4ba7-8c23-711c0cb84080 -->
- [x] 3.4 预约弹窗（过渡动效）+ toast 反馈 + `bookings.html` 我的预约（localStorage 持久化、取消 undo、名额回退）+ `about.html`；验证：浏览器预约成功 toast、刷新后我的预约仍在、取消 −1 且 undo +1 <!-- comet-task:c53623a0-fa7f-4453-a23c-000475975a33 -->

## 4. 文档与集成验收

- [x] 4.1 编写 README（venv 创建、依赖安装、`python app.py` 5001、pytest 运行说明）；验证：按 README 命令可复现启动与测试 <!-- comet-task:65d026dc-7b93-4db1-bbed-f3402a9ace45 -->
- [x] 4.2 集成验证：`python app.py` 监听 5001 可运行、pytest 全绿、浏览器抽查列表→详情→预约→我的预约→取消→undo 全链路；验证：三项均通过 <!-- comet-task:b345793a-573b-4cfd-acdb-31d7527504cf -->

## Workflow follow-up

- 审查要求满足后归档 change（/comet-archive）。
- 核对归档结果与交付方式。