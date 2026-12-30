# booking-management Specification

## Purpose

定义预约生命周期行为：创建校验与满额/截止拒绝、名额联动（+1/−1/undo 回补）、我的预约持久化与取消复原，保证前后端名额一致。

## Requirements

### Requirement: 预约表单校验
预约提交 SHALL 校验姓名与联络；缺失或格式无效时拒绝并明确提示，且不改变名额。

#### Scenario: 姓名或联络缺失
- **WHEN** 提交的姓名为空或联络为空
- **THEN** 系统拒绝预约并明确提示缺失字段，服务 registered 不变

#### Scenario: 联络格式无效
- **WHEN** 联络既非有效邮箱也非有效电话号码
- **THEN** 系统拒绝并提示联络格式错误，registered 不变

### Requirement: 满额拒绝
服务 registered 达到 cap 时，预约 SHALL 被拒绝并给出明确的已满提示。

#### Scenario: 满额服务预约
- **WHEN** 用户对 registered == cap 的服务提交预约
- **THEN** 系统拒绝并明确提示名额已满，registered 不变

### Requirement: 截止拒绝
系统 SHALL 以系统当前日期判定截止；截止后预约 SHALL 被拒绝并明确提示。

#### Scenario: 截止后预约
- **WHEN** 系统当前日期晚于服务 deadline 且用户提交预约
- **THEN** 系统拒绝并明确提示已过截止，registered 不变

#### Scenario: 测试日期可复现
- **WHEN** 自动化测试以 monkeypatch 固定系统当前日期
- **THEN** 截止判定使用固定日期，测试结果可复现

### Requirement: 成功预约名额递增
校验通过且未满额且未过截止时，预约 SHALL 成功并使 registered+1。

#### Scenario: 正常预约
- **WHEN** 用户对有余量且未过截止的服务提交有效姓名与联络
- **THEN** 系统创建预约记录，服务 registered+1，返回预约信息并给予成功反馈

### Requirement: 取消名额回退
取消预约 SHALL 使 registered−1，回退名额。

#### Scenario: 取消预约
- **WHEN** 用户取消一条自己的有效预约
- **THEN** 系统将该预约标记为已取消，对应服务 registered−1，页面给予取消反馈并提供 undo 入口

### Requirement: undo 复原
取消后用户 SHALL 可通过 undo 复原该预约，名额回补。

#### Scenario: 取消后 undo
- **WHEN** 用户在取消反馈提供的 undo 入口点击复原
- **THEN** 系统恢复该预约为有效，registered+1，并给予复原反馈

### Requirement: 我的预约持久化
我的预约 SHALL 以浏览器 localStorage 持久化，刷新后仍可查阅；页面 SHALL 展示当前浏览器的预约记录与状态。

#### Scenario: 刷新后仍在
- **WHEN** 用户预约成功后刷新页面或再次进入我的预约
- **THEN** 我的预约页仍展示该预约记录（含服务信息与状态）
