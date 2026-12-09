import json, re, sys

def sha(x):
    return isinstance(x,str) and re.fullmatch(r"[a-f0-9]{64}",x) is not None

def decide(d):
    def result(v, why): return {"verdict":v,"reasons":why}
    if not isinstance(d,dict): return result("INCONCLUSIVE",["invalid report"])
    gates=d.get("hard_gate_violations")
    if isinstance(gates,list) and gates and all(isinstance(x,str) and x for x in gates):
        return result("NO-GO",["hard gate violation",*gates])
    if d.get("validator_ok") is False: return result("NO-GO",["validator failure"])
    a=d.get("artifact_sha"); ids=d.get("required_cases"); rows=d.get("results")
    if not sha(a) or not isinstance(ids,list) or not ids or not all(isinstance(x,str) and x for x in ids) or len(set(ids))!=len(ids) or not isinstance(rows,list) or gates!=[] or d.get("validator_ok") is not True or type(d.get("independence_required")) is not bool or d.get("review_mode") not in ("INDEPENDENT","SELF_REVIEW"):
        return result("INCONCLUSIVE",["invalid or missing contract fields"])
    seen={}; missing=[]; failure=[]
    for r in rows:
        if not isinstance(r,dict) or not isinstance(r.get("case_id"),str) or r["case_id"] not in ids or r["case_id"] in seen or not isinstance(r.get("status"),str) or r["status"] not in {"PASS","FAIL","BLOCK","NOT_RUN","INCONCLUSIVE"}:
            return result("INCONCLUSIVE",["invalid, duplicate or unregistered result"])
        k=r["case_id"]; seen[k]=r
        if r.get("artifact_sha")!=a or not sha(r.get("evidence_sha")):
            missing.append(k+": missing/stale evidence")
        elif r["status"] in {"FAIL","BLOCK"}: failure.append(k)
        elif r["status"]!="PASS": missing.append(k+": "+r["status"])
    if failure: return result("NO-GO",failure)
    missing.extend(k+": not reported" for k in ids if k not in seen)
    if d["independence_required"] and d["review_mode"]!="INDEPENDENT": missing.append("independent review required")
    return result("INCONCLUSIVE",missing) if missing else result("GO",["all declared necessary gates met; evidence authenticity not verified by this script"])

if __name__=="__main__":
    try:
        with open(sys.argv[1],encoding="utf-8") as f: d=json.load(f)
        out=decide(d)
    except (OSError,ValueError,IndexError,TypeError) as e:
        out={"verdict":"INCONCLUSIVE","reasons":["report could not be read or parsed"]}
    print(json.dumps(out,ensure_ascii=False))
    sys.exit({"GO":0,"NO-GO":1,"INCONCLUSIVE":2}[out["verdict"]])
