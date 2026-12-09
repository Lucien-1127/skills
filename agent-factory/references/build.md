# 成品契約
按產品選必要檔案，不強制相同模板。Workflow 包含 inputs、nodes、dependencies、transition、failure、idempotency、postconditions；Agent 包含 objective、scope、inputs、outputs、capabilities、bindings、approval、state、budget、stop、verification；多代理另含角色、交接、寫入鎖與聚合規則。需要程式時提供實際可測程式、依賴與目標環境指令；僅有規格時標明待實作。單一代理不因複雜就必須拆成多人。各工具以目標端實際 schema 驗證。選技巧先對應具體失敗模式、效益與代價，不盲目採用新框架。成品內保留所有必要執行規則，獨立使用說明不能成為隱藏必要依賴。

每次交接保留 source_contract、revision、artifact_id、artifact_version、status、evidence、known_limits；原始需求與契約優先於下游摘要。方向錯回戰略、架構或契約錯回工廠、執行錯回執行端。未獲核准不得自行擴權或新增費用。跨平台移植先驗證宿主功能，缺失時降級或停止，不偽造相容性。
