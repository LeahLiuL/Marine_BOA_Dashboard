# Marine BOA Dashboard

对外看板地址：<https://leahliul.github.io/Marine_BOA_Dashboard/region_dashboard.html>
（访问 <https://leahliul.github.io/Marine_BOA_Dashboard/> 会自动跳转）

## 文件

| 文件 | 说明 |
| --- | --- |
| `region_dashboard.html` | 看板页面，依赖 Chart.js CDN |
| `region_dashboard_data.json` | 看板数据，由 `Schedule-Simulation` 仓库的 `build_region_dashboard_data.py` 生成 |
| `sync_dashboard.py` | 从 `Schedule-Simulation` 复制最新两个文件、更新 cache-bust 参数并推送到本仓库 |
| `index.html` | 根路径跳转到看板 |

## 数据来源

原始数据在 `LeahLiuL/Schedule-Simulation`（`shipping_data/`、`build_region_dashboard_data.py`）。
本仓库只存放生成好的静态页面与 JSON，不改动原仓库，原有链接全部保留。

## 更新看板

```bash
python sync_dashboard.py
```

脚本会：
1. 从 `C:\Users\leahliu\WorkBuddy\Schedule-Simulation` 复制 `region_dashboard.html` 与 `region_dashboard_data.json`；
2. 把页面里 `region_dashboard_data.json?v=...` 的查询串换成当前时间戳，避免浏览器/GitHub Pages 缓存旧数据；
3. 有变化才 commit，并用 token 推送到 `main`（token 读环境变量 `GITHUB_TOKEN` 或本目录 `.update_token`，不会写进仓库）。

GitHub Pages 构建通常 1 分钟内完成。
