# test-driven-development — 測試驅動開發

## 目的

讓 agent 在寫正式程式碼前，先寫一個會失敗的測試，確認它真的測到行為，再寫最小程式碼通過。避免「先寫再補測試」造成測試從未失敗、證明不了能抓 bug。

## 檔案結構

```
test-driven-development/
├── SKILL.md        # 主指令（agent 載入）
├── README.md       # 人類閱讀：目的、來源、限制
└── TEST-CASES.md   # 測試案例與基線對照
```

## 核心流程

RED（寫失敗測試）→ 驗證 RED → GREEN（最小程式碼）→ 驗證 GREEN → REFACTOR → 重複。

## 例外

一次性原型、產生器程式碼、**設定檔**（需向使用者確認）。「這次先跳過」不是例外。

## 與 skill-testing 的關係

- 測試本身要能失敗才算有效；不能只看「有沒有寫測試」。
- 驗證 skill 時用 `skill-testing` 的四級證據與狀態碼。
- 自檢不是獨立驗證；L4 需非產出者。

## 上游來源、版本與授權

- **上游**：`obra/superpowers` **v7.0.2**（MIT License）。
- **參考檔案**：`skills/test-driven-development/SKILL.md`、`writing-good-tests.md`。
- **選摘內容**：鐵律、RED/GREEN/REFACTOR 與驗證點、反合理化表、紅旗、「跑專案完整測試」要求、設定檔例外。
- **未選摘**：superpowers 的七步流程、特定語言範例堆疊、harness hook。
- **本地調整**：明確標示「設定檔例外」對應本專案大量設定類工作；「跑整個專案測試」列為必做。

## 限制

- 不適用於一次性探索；例外需明示。
- 行為測試受模型與版本影響，需記錄版本。
- 不取代 `skill-testing` 的獨立驗證。
