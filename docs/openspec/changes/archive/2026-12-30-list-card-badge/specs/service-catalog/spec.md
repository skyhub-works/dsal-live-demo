# Spec Delta

## ADDED Requirements

### Requirement: 列表卡片状态徽章
列表卡片 SHALL 按报名比例展示状态徽章：registered>=capacity 为「已滿」；registered/capacity>=80% 且未满为「即將滿額」；其他为「報名中」。徽章颜色 SHALL 分别为 coral、amber、jade。`/api/services` SHALL 提供与阈值一致的计算字段 `badge`（full/almost_full/open）。

#### Scenario: 已满徽章
- **WHEN** 服务 registered == capacity
- **THEN** 卡片显示「已滿」徽章（coral），API badge=full

#### Scenario: 即将满额徽章
- **WHEN** 服务 registered/capacity >= 0.8 且 registered < capacity
- **THEN** 卡片显示「即將滿額」徽章（amber），API badge=almost_full

#### Scenario: 报名中徽章
- **WHEN** 服务 registered/capacity < 0.8
- **THEN** 卡片显示「報名中」徽章（jade），API badge=open

### Requirement: 列表卡片剩余名额文本
列表卡片 SHALL 显示剩餘名額文本，数值等于 capacity − registered。

#### Scenario: 剩余文本
- **WHEN** 列表渲染服务卡片
- **THEN** 卡片显示「剩餘 N」，N = capacity − registered