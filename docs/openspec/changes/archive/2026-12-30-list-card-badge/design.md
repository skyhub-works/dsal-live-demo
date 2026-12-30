---
comet_change: list-card-badge
role: technical-design
canonical_spec: openspec
---

# Design（tweak 简短）

## Context

mini-booking 已交付列表/详情/预约全链路；`/api/services` 已含 reg/cap。本次仅展示层增强，见 proposal 与 delta spec。

## Decisions

1. **badge服务端计算**：`booking/routes.py::service_to_dict` 增 `badge` 字段，单一函数 `badge_for(reg, cap)`：reg>=cap→full；reg/cap>=0.8→almost_full；否则 open。理由：阈值逻辑可 pytest 断言，前端只渲染不重复逻辑。备选「纯前端计算」被弃：展示断言无法覆盖。
2. **前端渲染**：main.js cardHTML 在照片右上角渲染 `.badge-state`（full=coral/almost=amber/open=jade），文案 已滿/即將滿額/報名中；剩餘文本沿用「剩餘 N」（N=cap−reg）。
3. **样式**：style.css 增 `.badge-state` 三态色（复用色板变量），位置与原型 badge-state 一致。
4. **测试**：tests/test_api.py 增展示断言：三档阈值（种子 3=full；2/4/6=almost；1/5=open）+ badge 字段存在 + 剩餘=cap−reg；既有 8 用例保持绿。

## Risks / Trade-offs

- [阈值边界 80% 恰好相等] → 用 >= 判定，测试覆盖 0.8 边界（可构造临时服务或断言种子比例）
- [仅展示层] → 不触碰预约/取消/截止逻辑，回归风险低

## 测试策略

pytest 全量（既有 8 + 新增展示断言）；浏览器抽查徽章三态与剩餘文本。