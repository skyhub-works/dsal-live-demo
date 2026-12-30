# site-presentation Specification

## Purpose

定义迷你站外壳与呈现行为：导航结构、色板与字体、hero 与卡片视觉、动效与 toast 反馈、响应式与滚动条，保证一致、可读的 civic 风格体验。

## Requirements

### Requirement: 导航结构
导航 SHALL 包含 服务列表／我的预约／关于 三个入口；我的预约入口 SHALL 在所有页面常驻。

#### Scenario: 我的预约常驻
- **WHEN** 用户处于列表、详情或关于任一页面
- **THEN** 导航同时显示服务列表、我的预约、关于，且我的预约可点击跳转

### Requirement: 色板与字体
站点 SHALL 使用 civic petrol（#0E3A4A/#12566B/#177E89）、amber（#E8A13A）、jade（#2E9E6B）、coral（#E4573D）色板；标题 SHALL 使用衬线字体（Noto Serif TC），正文 SHALL 使用 Noto Sans TC；文字与背景 SHALL 保持可读对比度。

#### Scenario: 色板与字体落地
- **WHEN** 用户访问任一页面
- **THEN** 主色取自指定色板，标题衬线、正文 Noto Sans TC，正文与背景对比可读

### Requirement: 导航与 hero 呈现
导航 SHALL 为 sticky 毛玻璃并带 logo；首页 hero SHALL 使用真实照片背景、多段渐变叠加与内嵌搜索框。

#### Scenario: sticky 毛玻璃导航
- **WHEN** 用户滚动页面
- **THEN** 导航保持置顶并呈毛玻璃效果，且展示 logo

#### Scenario: hero 视觉
- **WHEN** 用户访问首页
- **THEN** hero 展示真实照片背景、多段渐变叠加与内嵌搜索框

### Requirement: 卡片 hover 抬升
服务卡片 SHALL 在 hover 时产生抬升反馈。

#### Scenario: hover 抬升
- **WHEN** 鼠标悬停服务卡片
- **THEN** 卡片产生上移与阴影加深的过渡效果

### Requirement: 抽屉/弹窗过渡与 toast 反馈
预约抽屉/弹窗 SHALL 具备开合过渡动效；预约成功、拒绝、取消、undo SHALL 以 toast 给予反馈。

#### Scenario: 弹窗过渡
- **WHEN** 用户打开或关闭预约弹窗/抽屉
- **THEN** 遮罩与内容呈现平滑过渡动效，而非瞬间出现/消失

#### Scenario: 操作 toast
- **WHEN** 发生预约成功、拒绝、取消或 undo
- **THEN** 页面弹出对应 toast 反馈（拒绝 toast 明确说明原因）

### Requirement: 移动端适配与滚动条
移动端视口 SHALL 采用单列卡片布局；站点 SHALL 使用自定义滚动条样式。

#### Scenario: 移动端单列
- **WHEN** 视口宽度进入移动端断点
- **THEN** 服务卡片单列排布，导航与筛选可用

#### Scenario: 自定义滚动条
- **WHEN** 页面产生滚动
- **THEN** 滚动条呈现与色板一致的自定义样式
