# opencodeskill — 智研 OpenCode Skills 集合

智研（Zhiyan）的 OpenCode skills 集合，供 OpenCode for Android 使用。

## 技能列表

| 技能 | 說明 |
|---|---|
| agy-adb-bridge | Android ADB / Shizuku 橋接，取得 uid=2000(shell) 權限 |
| artex-blue-team | 藍隊偵測工程：Sigma/Suricata 日誌獵捕、MITRE ATT&CK 覆蓋 |
| compose-preview | Android Jetpack Compose @Preview 渲染 |
| device-hub | Android 裝置與 AVD（虛擬裝置）管理 |
| github | GitHub MCP Server（91 工具）+ Git/GH CLI 工作流 |
| review-helper | 程式碼審查：分級回報問題 + 可執行修正建議 |
| skill-testing | 技能驗收測試：正向/負向/邊界/回歸 |
| systematic-debugging | 系統化除錯：先根因、後修法 |
| test-driven-development | 測試驅動開發：RED-GREEN-REFACTOR |
| writer-compiler | 寫手系統指令編譯 |

## 安裝

把 skill 目錄複製到 OpenCode 的 skills 目錄：

```text
~/.config/opencode/skills/
├── agy-adb-bridge/
├── artex-blue-team/
├── compose-preview/
├── device-hub/
├── github/
├── review-helper/
├── skill-testing/
├── systematic-debugging/
├── test-driven-development/
└── writer-compiler/
```

每個 skill 一個目錄，含 `SKILL.md`（frontmatter: `name` + `description`）及相關文件。

## 授權

MIT（隨 zhiyan-legal 專案）。
