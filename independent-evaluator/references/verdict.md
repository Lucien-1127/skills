# rc.2 裁決資料契約

## 唯一入口
Python 3.11+ 標準函式庫，唯讀、無網路、無發布動作：

```bash
python3 scripts/verdict.py report.json --plan approved-plan.json --plan-sha <獨立事前紀錄的計畫SHA256> --artifact candidate.zip --evidence-root ./evidence
```

`verify_closeout.py` 原封沿用 strata-skill PR #8 head `53d632f239217b63b3dfee99b7d4fbc49596b517`，Git blob `eae61bcffd52b726e5d7e40149fa330f91d23b99`。來源：[原始碼](https://github.com/Lucien-1127/strata-skill/blob/53d632f239217b63b3dfee99b7d4fbc49596b517/agent-evidence-closeout-gate/scripts/verify_closeout.py)。`_aggregate.py` 是 rc.1 原版的內部聚合器，保留歷史回歸介面，**禁止作為對外放行入口**。`verification-before-completion` 仍為新鮮證據原則，不另建裁判。

## 獨立計畫（先於正式測試凍結）
`approved-plan.json`：`task_id`、`objective`、`artifact_sha`（實際候選檔 SHA256）、`independence_required: true`、`max_attempts`（1–50；本工廠仍遵守最多三輪修復、兩輪無改善）、`cases`（物件：唯一可攜式 case_id 對應 functional/safety/regression/customer，必須覆蓋四類，最多40案；多產品分報告另做整合門檻）。計畫 SHA 必須由獨立審查者事前記錄，不從製作者報告取得；命令行所提供的路徑與指紋須經授權。腳本無法認證提供者身分或證明真正事前凍結。

## 執行報告
沿用 rc.1 `artifact_sha`、`independence_required`、`review_mode`、`required_cases`、`results`、`hard_gate_violations`、`validator_ok`；新增 `plan_sha`、`attempts`。每筆實際 PASS/FAIL 需 `case_id`、`artifact_sha`、`status`、`executed: true`、`exit_code`、`evidence_path`（相對於核准根目錄）、`evidence_sha`（實際檔案 SHA256）。未執行標 NOT_RUN，不能放入假的 exit code、證據。報告 `validator_ok` 不是底層實跑證明；入口直接調用已封裝的底層驗證器。

## 映射及裁決
- `required_cases` 必須與獨立計畫完全相等，維度由計畫而非報告指定；`artifact_sha` 與實際候選檔、`plan_sha` 與計畫實際檔案一致。
- 底層 report：`schema_version: 1.0`、task_id/objective、attempts/max_attempts、status、blockers、checks。每筆 PASS/FAIL 映射為 `result: pass/fail`，沿用實際 exit code、證據路徑與 SHA256。未完成則底層 `unverified`，不冒充 completed。
- 已確認硬門檻失敗、可核對必要案例失敗、偽造/遺失/竄改已聲稱通過的證據、計畫篡改或底層 invalid：NO-GO（exit 1）。缺少執行環境、版本不符、必要測試/證據尚未產生、缺獨立審查：INCONCLUSIVE（exit 2）。
- 底層 evidence_consistent 且內部聚合通過時：`eligible_for_independent_review: true`，仍 INCONCLUSIVE/exit 2。**機械入口永不直接回傳發布 GO。** 真正 GO 由獨立審查者以原始契約、計畫核准紀錄、實際執行及客戶成果獨立核實後另行裁決；不等於部署授權。
- 原始碼、計畫及證據根目錄需可信、唯讀且隔離，避免並行竄改；校驗 bytes 不證明內容為真。機械驗證器本身不可用時，不得冒稱已執行。
