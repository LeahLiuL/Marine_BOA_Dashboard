# Marine BOA Dashboard

对外看板地址：<https://leahliul.github.io/Marine_BOA_Dashboard/region_dashboard.html>
（访问 <https://leahliul.github.io/Marine_BOA_Dashboard/> 会自动跳转）

## 文件

| 文件 | 说明 |
| --- | --- |
| `region_dashboard.html` | 看板页面，依赖 Chart.js CDN |
| `region_dashboard_data.json` | 看板数据，由 `Schedule-Simulation` 仓库的 `build_region_dashboard_data.py` 生成 |
| `bunker_data.json` | 加油量聚合数据（仅 MT 数量、周/月/港口），由 `build_bunker_dashboard_data.py` 从本地 P 盘燃油日志生成；**不含任何价格/金额/供应商信息** |
| `sync_dashboard.py` | 从 `Schedule-Simulation` 复制最新页面与两个 JSON、更新 cache-bust 参数并推送到本仓库 |
| `index.html` | 根路径跳转到看板 |

## 数据来源

原始数据在 `LeahLiuL/Schedule-Simulation`（`shipping_data/`、`build_region_dashboard_data.py`）。
本仓库只存放生成好的静态页面与 JSON，不改动原仓库，原有链接全部保留。

## 更新看板

```bash
python sync_dashboard.py
```

脚本会：
1. 从 `C:\Users\leahliu\WorkBuddy\Schedule-Simulation` 复制 `region_dashboard.html`、`region_dashboard_data.json`、`bunker_data.json`；
2. 把页面里两个 JSON 的 `?v=...` 查询串换成当前时间戳，避免浏览器/GitHub Pages 缓存旧数据；
3. 有变化才 commit，并用 token 推送到 `main`（token 读环境变量 `GITHUB_TOKEN` 或本目录 `.update_token`，不会写进仓库）。

GitHub Pages 构建通常 1 分钟内完成。
