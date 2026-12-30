# Verification Report: list-card-badge

## Summary

| 维度 | 结果 |
|------|------|
| Completeness | 4/4 tasks；delta spec 2 需求 4 场景覆盖 |
| Correctness | badge 三档阈值（含 0.8 边界）与剩餘=cap−reg 实现一致；pytest 9 绿；浏览器 6/6 PASS |
| Coherence | 仅展示层+badge query 字段，未触碰业务规则；与 design 一致 |

## delta spec 一致性（service-catalog）

- 列表卡片状态徽章：badge_for(reg,cap) 阈值 reg>=cap→full、>=0.8→almost_full、其他 open；CSS .badge-state full=coral/almost=amber/open=jade；API badge 字段一致。场景：已满/即将满额/报名中 由 test_list_badge_display（种子映射+边界 80/79/100/0）与浏览器逐卡核对覆盖。
- 列表卡片剩余名额文本：cardHTML「剩餘 N」N=cap−reg；浏览器 6/6 数值核对 PASS。

## 审查

review_mode=off（tweak 预设）：跳过独立审查，原因记录于此；light verify 以 pytest+浏览器抽查覆盖。

## 证据

- pytest：`.venv\Scripts\python.exe -m pytest tests` → 9 passed（最终复跑）
- 浏览器：badge_list.png；6/6 徽章文本/颜色与 API 一致，剩餘数值正确，控制台无错误
- 运行：app.py 5001 单一新服务（清理旧占端口进程后）

## 已接受偏差

- 无业务规则变更；live DB 因先前演示预约 reg 偏移（如服务1=160→80%→almost_full），阈值按实际 reg/cap 判定，符合 spec

<!-- comet-check-results -->

| 检查 | 结果 | 说明 |
| --- | --- | --- |
| pytest (tests/) | passed | 9 passed（最终复跑）：既有 8 + 展示断言三档阈值含边界 |
| 浏览器徽章/剩餘抽查 | passed | 6/6 PASS，控制台无错误；badge_list.png |
| delta spec 一致性 | passed | service-catalog 2 需求 4 场景与实现一致 |
| 独立审查 | not-run | tweak 预设 review_mode=off，跳过原因记录于报告 |

<!-- /comet-check-results -->