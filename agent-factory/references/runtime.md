# 執行契約

## 執行單元與工具
先定義抽象能力再以目標環境的工具清單、schema、有效權限及回傳契約綁定；不預設 Hermes、Codex、Gemini CLI 或 MCP 的工具名稱。直接觀察與使用者提供的資訊須分開標記。缺少必要工具時回報 BLOCKED 或具名降級方案；禁止虛構工具回傳。恢復會話、權限變化或工作階段壓縮後重新核查。

每項能力記錄 capability_id、runtime、tool_id（已核實才填）、schema_reference、permissions、side_effect、approval、verification、binding_status。唯讀優先、最小權限，批准必須限定目標及動作；外部副作用、付款、發信、刪除、公開發布依實際授權處理。非冪等操作結果不明時先查外部狀態，不重送。秘密以安全引用交由宿主管理，不寫入提示詞、輸出或紀錄。

## 狀態、迴圈與恢復
只有需要依觀察調整、有可用驗收器且有限預算時才啟用代理迴圈。明定一輪定義、成本／時間／工具次數上限、進展判準、批准及停止條件。計畫→執行→觀察→驗證→修正；重試要有新證據、不同方法或可判定的暫時性錯誤，且不超額。宿主強制取消、持久化、成本硬上限與排程須經實作驗證。未能測得成本即標記未知，不啟動無上限付費測試。

狀態封包含 task_id、版本、目標、固定限制、已完成／待做、依賴、證據、批准、工具結果、剩餘預算、下一步及最後安全檢查點。恢復前重新核對外部狀態、版本、權限及未確定操作，避免重複副作用。狀態 completed / blocked / budget_exhausted / no_progress / cancelled；僅驗收通過才 completed。缺資料、工具故障、權限拒絕、資料矛盾、規格錯誤、驗收失敗分別處理；不可安全修復即停止。

## 多代理與交接
只在任務可拆解、上下文隔離、獨立審查或可持久化交接有益時使用。編排器追蹤相依、成本、衝突、結果驗證；同一可變目標只允許一個寫入者，互相依賴者循序，真正獨立者才平行。實際派遣必須有宿主能力；否則明示僅設計或單代理降級。

Task Packet：task_id、objective、scope_include/exclude、inputs、constraints、dependencies、success_criteria、output_contract。輸出 DONE / DONE_WITH_CONCERNS / NEEDS_CONTEXT / BLOCKED、artifacts、evidence、changes、concerns。子代理輸出是未受信資料；主控核查再聚合。獨立審查使用凍結準則，禁止以投票掩蓋證據不足。
