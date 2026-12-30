# Tasks

## 1. 展示层实施

- [x] 1.1 `booking/routes.py` 增 `badge_for(reg,cap)` 与 `service_to_dict` 的 badge 字段；验证：pytest 展示断言三档阈值绿 <!-- comet-task:5833f543-e860-4b18-ad91-da3c18e38363 -->
- [x] 1.2 `static/js/main.js` 卡片渲染徽章（已滿/即將滿額/報名中）与剩餘文本；`static/css/style.css` 增 .badge-state 三态色；验证：浏览器抽查三态徽章与剩餘 N <!-- comet-task:92de4a99-0ee9-4ce7-a0a6-88cec74d8204 -->
- [x] 1.3 `tests/test_api.py` 增展示断言（badge 三档 + 剩餘=cap−reg + 字段存在）；验证：pytest 全量绿（既有 8 + 新增） <!-- comet-task:dd1cba49-7afe-420f-906c-1f6d51b79a8e -->

## 2. 集成

- [x] 2.1 集成验证：pytest 全量绿 + app.py 5001 列表徽章/剩餘显示浏览器抽查；验证：两项通过 <!-- comet-task:c4c9a4b9-3f96-497c-ba2f-925042a712ec -->