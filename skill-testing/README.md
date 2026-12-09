# skill-testing — 技能行為驗證方法

## 目的

提供一套可重複的流程，驗證一個 skill 是否：

1. 在該觸發時觸發、不該觸發時不觸發；
2. 讓 agent 的行為真的改變（不是只讀了描述）；
3. 在修改後沒有回歸。

本 skill 是**方法論**，不綁定任何特定模型或 harness；OpenCode、Claude Code、Codex 等只要能載入 Agent Skills 即可使用。

## 檔案結構

```
skill-testing/
├── SKILL.md        # 主指令（agent 載入）
├── README.md       # 人類閱讀：目的、來源、限制
└── TEST-CASES.md   # 測試案例、基線對照程序、證據模板
```

## 安裝

放入 OpenCode 的技能目錄即可：

```
~/.config/opencode/skills/skill-testing/
```

`opencode.json` 的 `skills.paths` 已指向該目錄時，重新載入後會出現在技能清單。

## 四級證據模型（重點）

| 等級 | 一句話 | 誰能做 |
|---|---|---|
| L1 靜態檢查 | 規格與結構對不對 | 任何人 |
| L2 模擬測試 | 流程跑得通嗎 | 產出者 |
| L3 實際 Agent 行為測試 | agent 真的照做了嗎 | 產出者（屬自檢） |
| L4 獨立驗證 | 別人重跑也一樣嗎 | 非產出者 |

**只有 L4 能放行。** L3 由產出者自己做，只能說「我測過」，不能說「已驗證」。

## 五種判定狀態

`PASS` / `FAIL` / `BLOCKED` / `NOT_RUN` / `INCONCLUSIVE`，定義見 `SKILL.md`。重點：

- `NOT_RUN` 不等於通過；
- `INCONCLUSIVE` 不等於失敗，但要說明為什麼判不出來；
- 沒有證據就不要給 `PASS`。

## 與 prompt-factory 的關係

- **prompt-factory**：生產 skill（需求 → 乾淨技能 + 使用說明）。
- **skill-testing**：驗證 skill（案例 → 基線 → 對照 → 判定 → 證據）。

兩者不重複：一個負責「做出來」，一個負責「證明可用」。

## 上游來源、版本與授權

- **上游**：`obra/superpowers` **v7.0.2**（MIT License）。
- **參考檔案**：
  - `skills/writing-skills/SKILL.md`（微測試、反合理化、紅旗、description 只寫觸發）
  - `skills/writing-skills/references/testing-skills-with-subagents.md`（壓力情境）
  - `skills/writing-skills/references/bulletproofing.md`（堵漏洞）
  - `skills/writing-skills/references/discovery.md`（description、命名、token 預算）
- **選摘內容**：微測試紀律（無指引對照組、5+ 重複、人工判讀）、壓力情境、反合理化表、紅旗清單、description 只寫「何時使用」、載入成本控制。
- **未選摘**：superpowers 的七步強制流程、TDD 全套實作、特定模型的 hook／bootstrap 機制。
- **另行參考**：本專案 2026-12-08 的 prompt-factory 描述改寫實驗（8 個樣本、兩臂對照），以及 STRAT_PARTNER 的證據分級概念。

授權說明：上游為 MIT，本檔為其方法之改寫與中文化，保留相同授權。

## 限制

- 本 skill 不能取代獨立驗證；L4 需要非產出者執行。
- 行為測試結果受模型、版本、環境影響，須記錄版本。
- 不做自動化排程；每次驗證需人工觸發。
