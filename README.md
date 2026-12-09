# skills — 智研 OpenCode Skills 集合

智研（Zhiyan）的 OpenCode skills 集合，供 OpenCode for Android 使用。

## 三工廠（Agent / Skill / Prompt Factory + 獨立驗收）

| 技能 | 說明 |
|---|---|
| agent-factory | 代理工廠——設計、製造、驗收 AI 代理與工作流（v1.0.0-rc.2） |
| skill-factory | 技能工廠——提煉、封裝、驗收可重用技能（v1.0.0-rc.2） |
| prompt-factory | 提示詞工廠 v10.4.0（獨立版） |
| independent-evaluator | 獨立品質驗收——測試、證據、版本、發布裁決（v1.0.0-rc.2） |

> 三工廠各自獨立版本（不合併）；`independent-evaluator` 是共用驗收，不是第四個工廠。

## 治理 / 開發

| 技能 | 說明 |
|---|---|
| skill-qc | 技能驗收品管 |
| strat-partner | 戰略治理 |

## 法律

| 技能 | 說明 |
|---|---|
| zhiyan-legal | 智研台灣法律分析 |

## 工具 / 開發

| 技能 | 說明 |
|---|---|
| agy-adb-bridge | Android ADB / Shizuku 橋接 |
| artex-blue-team | 藍隊偵測工程 |
| compose-preview | Android Compose Preview 渲染 |
| device-hub | Android 裝置與 AVD 管理 |
| github | GitHub MCP + Git/GH CLI |
| review-helper | 程式碼審查 |
| skill-testing | 技能驗收測試 |
| systematic-debugging | 系統化除錯 |
| test-driven-development | 測試驅動開發 |
| writer-compiler | 寫手系統指令編譯（含 prompt-factory v11.2.0） |

## 技能詳細說明

### agy-adb-bridge — Android ADB / Shizuku 橋接
- **用途**：在 Android 上取得持久的 uid=2000(shell) 權限，執行 ADB / Shizuku 命令。
- **何時使用**：檢查、配對、重連、除錯 elevated shell / rish 權限時。
- **主要功能**：android-tools（adb + adbkey + tcpip 5555）、零輪詢 mDNS 發現、自癒 rish 包裝（2 秒 MIUI 安全 Shizuku fallback）。

### artex-blue-team — 藍隊偵測工程
- **用途**：藍隊偵測工程、Sigma/Suricata 日誌獵捕、MISP/CSV 威脅情報匯出、MITRE ATT&CK v16 覆蓋分析、唯讀主機取證。
- **何時使用**：疑似主機活動、用 Sigma/Suricata 規則獵捕 web/proxy/process 日誌、匯出 IOC 與 ATT&CK 覆蓋。
- **來源**：移植自 jiwoochris/artex-global。

### compose-preview — Android Compose Preview
- **用途**：用 `android preview render` 渲染 Jetpack Compose @Preview 函式，顯示在 Compose Preview 面板。
- **何時使用**：想看 Compose 預覽、或檢視 UI 修改結果時（改完程式碼要重新渲染）。

### device-hub — Android 裝置管理
- **用途**：管理 Android 裝置與 AVD（列表、啟動、停止、建立、移除），列出 adb 連線的實體裝置，鏡像與控制畫面（video / touch / keyboard / mouse）。
- **何時使用**：需要管理 AVD、鏡像控制裝置、用 `android layout` / `android screen` / `adb` 檢視畫面時。

### github — GitHub MCP + Git/GH CLI
- **用途**：原生 Android ARM64 GitHub MCP Server（v2.1.0，91 工具）+ Bionic Git/GH CLI 工作流。
- **何時使用**：處理 GitHub repo、PR、Issue、code review、workflow run、git push/clone（Android 上）。
- **特色**：零 Docker、自動 OAuth token 發現（gh / ~/.netrc / PAT）。

### review-helper — 程式碼審查
- **用途**：分級回報程式碼 / PR 審查的問題，給出可執行的修正建議。
- **何時使用**：使用者要求程式碼審查、PR 審查、評估修改檔案風險時。

### skill-testing — 技能驗收測試
- **用途**：驗證 skill 行為、判斷是否正確觸發、建立「無技能／有技能」基準對照、產出驗收報告。
- **何時使用**：建立或修改 skill 後需驗證時。
- **涵蓋**：正向、負向、邊界、指令衝突、觸發與不應觸發、回歸測試。

### systematic-debugging — 系統化除錯
- **用途**：在提出修法前先做根因調查。
- **何時使用**：遇到 bug、測試失敗、非預期行為、效能或建置問題時。
- **原則**：先根因、後修法，避免盲目重試與症狀修補。

### test-driven-development — 測試驅動開發
- **用途**：先寫失敗測試再寫最小程式碼。
- **何時使用**：實作功能、修 bug、重構程式碼前。
- **涵蓋**：RED-GREEN-REFACTOR、反合理化、設定檔例外。

### writer-compiler — 寫手系統指令編譯
- **用途**：編譯「寫手系統指令」（生成寫手指令、做主題寫手、編譯寫手 prompt）。
- **何時使用**：需要編譯寫手指令時。
- **邊界**：直接寫文章、一般提示詞優化不觸發。

### zhiyan-legal — 智研台灣法律分析
- **用途**：台灣法律問題分析與研究，先查法條 / 判決 / 來源，綁定主張與證據，資料不足就標示不硬猜。
- **何時使用**：問台灣法律問題、需要法條依據或判決研究時。
- **原則**：寧可說不知道，不隨意捏造；每個硬結論都附可驗證來源。

### skill-qc — 技能驗收品管
- **用途**：對任何 OpenCode 技能（SKILL.md）執行可重複、可追溯、可裁決的驗收。
- **何時使用**：新增、修改、封裝、遷移或上線 skill 前。
- **內容**：門檻／內容／品質三層 checklist、逐字對照方法、測試範圍、驗收裁決語彙。

### strat-partner — 自適應戰略治理協議
- **用途**：重大決策、架構選型、風險管理、多目標權衡的治理流程。
- **何時使用**：涉及重大決策、需要證據查證或反方檢驗時。
- **內容**：治理流程、證據規則、執行邊界、驗收標準（Strata Core v5.2 RC2）。

### agent-factory — 代理工廠
- **用途**：設計、製造、優化及驗收 AI 代理與可執行工作流。
- **版本**：v1.0.0-rc.2（候選版）

### skill-factory — 技能工廠
- **用途**：提煉、建立、優化、封裝及驗收可重用 AI 技能。
- **版本**：v1.0.0-rc.2（候選版）

### independent-evaluator — 獨立品質驗收
- **用途**：以原始證據獨立驗收 AI 產物、版本、功能與安全。
- **版本**：v1.0.0-rc.2（候選版）

### prompt-factory — 提示詞工廠（v10.4.0）
- **用途**：建立、優化、評估與壓縮提示詞、系統指令、Agent 提示詞及多代理編排指令。
- **版本**：v10.4.0（既有獨立版）

## 安裝

### 一鍵安裝

```bash
git clone https://github.com/Lucien-1127/skills.git
cd skills
bash install.sh
```

### 手動安裝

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
├── writer-compiler/
└── zhiyan-legal/
```

每個 skill 一個目錄，含 `SKILL.md`（frontmatter: `name` + `description`）及相關文件。

## 授權

MIT（隨 zhiyan-legal 專案）。
