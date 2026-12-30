# service-catalog Specification

## Purpose

提供市民对公共服务目录的浏览行为：列表卡片、即时搜索/筛选/排序、服务详情与同类型推荐，以及无结果时的空态提示。

## Requirements

### Requirement: 服务列表卡片信息
列表页 SHALL 为每个服务渲染一张卡片，包含：独立代表图、类型徽章、标题、机构、日期、名额进度条、剩余名额、费用、预约 CTA、详情入口。

#### Scenario: 列表卡片要素完整
- **WHEN** 用户访问服务列表页
- **THEN** 每张服务卡片同时展示代表图、类型徽章、标题、机构、日期、名额进度条、剩余名额、费用、预约 CTA 与详情入口

#### Scenario: 每服务独立代表图
- **WHEN** 列表渲染全部服务
- **THEN** 每张卡片使用其自身的本地代表图（static/img），不共用、不使用占位图

### Requirement: 即时搜索
搜索 SHALL 匹配标题、机构与描述，输入即时刷新结果。

#### Scenario: 关键词命中
- **WHEN** 用户输入包含于某服务标题/机构/描述的关键词
- **THEN** 列表即时仅显示匹配的服务

### Requirement: 类型 pill 筛选
列表 SHALL 提供类型 pill（含「全部」），点选后即时按类型过滤。

#### Scenario: 按类型筛选
- **WHEN** 用户点击某一类型 pill
- **THEN** 列表即时仅显示该类型服务，且该 pill 呈选中态

#### Scenario: 恢复全部
- **WHEN** 用户点击「全部」
- **THEN** 列表恢复显示全部服务（仍受当前搜索与排序约束）

### Requirement: 即时排序
列表 SHALL 提供日期/剩余名额/名称三种排序，切换后即时重排。

#### Scenario: 排序切换生效
- **WHEN** 用户切换排序方式
- **THEN** 列表即时按所选方式重排（日期升序、剩余名额升序、名称按字序）

### Requirement: 空态提示
搜索或筛选无结果时，列表 SHALL 显示空态提示而非空白区域。

#### Scenario: 无结果
- **WHEN** 搜索关键词或筛选组合未匹配任何服务
- **THEN** 页面显示空态提示文案，并保留搜索/筛选控件供用户调整

### Requirement: 详情整图展示
详情页 SHALL 以 letterbox 方式完整展示服务代表图，不裁切。

#### Scenario: 整图不裁切
- **WHEN** 用户进入服务详情
- **THEN** 代表图以保留原始宽高比的 letterbox 方式完整呈现（不足处背景填充），无裁切

### Requirement: 详情信息与议程
详情 SHALL 展示多段介绍、议程时间线、机构、联络、费用、截止、名额信息，并提供预约 CTA。

#### Scenario: 详情要素完整
- **WHEN** 用户进入服务详情
- **THEN** 页面展示多段介绍、以时间线形式呈现的议程、机构/联络/费用/截止/名额与预约 CTA

### Requirement: 同类型推荐
详情 SHALL 推荐同类型的其他服务。

#### Scenario: 推荐列表
- **WHEN** 用户查看某服务详情
- **THEN** 页面展示同类型的其他服务（排除当前服务）作为推荐，可点击跳转对应详情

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
