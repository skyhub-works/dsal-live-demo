# Proposal

## Why

列表卡片目前仅有名额进度条与剩余数字，缺乏直观的状态徽章，用户无法一眼区分「報名中／即將滿額／已滿」。本次补齐展示层徽章与剩餘名額文本，阈值明确、不改业务规则。

## What Changes

- 列表卡片新增状态徽章：已滿（reg>=cap，coral）、即將滿額（reg/cap>=80%，amber）、報名中（其他，jade）
- 卡片明确剩餘名額文本（剩餘 = cap − reg）
- `/api/services` 增加展示层计算字段 `badge`（open/almost_full/full），阈值逻辑服务端单一入口，便于 pytest 展示断言
- 前端卡片渲染徽章与剩餘文本；新增 pytest 展示断言（阈值三档 + 剩餘计算）
- 非目标：不改预约/取消/截止/名额联动规则；详情页不在本次范围

## Capabilities

### New Capabilities

（无）

### Modified Capabilities

- `service-catalog`: 列表卡片新增状态徽章与剩餘名額展示要求（阈值三档）

## Impact

- 代码：booking/routes.py（service_to_dict 增 badge）、static/js/main.js（卡片渲染）、static/css/style.css（徽章样式）、tests/test_api.py（展示断言）
- API：仅新增 badge 字段，其余契约不变；无 schema 变更、无业务规则变更