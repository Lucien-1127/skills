"""Factory rc.2 mechanical gate; never issues a release GO by itself.
Requires Python 3.11+. All inputs are untrusted except separately approved paths
and the independently recorded plan digest supplied by the caller.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import verify_closeout as upstream
from _aggregate import decide as aggregate, sha


def output(verdict, reasons, mechanical='NOT_RUN', eligible=False, **extra):
    return {'verdict': verdict, 'reasons': reasons, 'mechanical_verdict': mechanical,
            'eligible_for_independent_review': eligible, 'release_authorized': False, **extra}


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def decide(report, plan, plan_sha, artifact_sha, evidence_root):
    if not isinstance(report, dict) or not isinstance(plan, dict):
        return output('INCONCLUSIVE', ['missing/invalid report or approved plan'])
    gates = report.get('hard_gate_violations')
    if isinstance(gates, list) and gates and all(isinstance(x, str) and x for x in gates):
        return output('NO-GO', ['reported hard gate violation', *gates])
    if report.get('validator_ok') is False:
        return output('NO-GO', ['reported validator failure'])
    if not sha(plan_sha) or not sha(artifact_sha) or plan.get('artifact_sha') != artifact_sha or report.get('artifact_sha') != artifact_sha or report.get('plan_sha') != plan_sha:
        return output('INCONCLUSIVE', ['missing/stale artifact or plan binding'])
    cases = plan.get('cases')
    if not isinstance(cases, dict) or not (1 <= len(cases) <= upstream.MAX_CHECKS) or not all(isinstance(k, str) and upstream.NAME.fullmatch(k) and isinstance(v, str) and v in upstream.DIMENSIONS for k,v in cases.items()):
        return output('INCONCLUSIVE', ['invalid approved case mapping (max 40 per report)'])
    if set(cases.values()) != upstream.DIMENSIONS or plan.get('independence_required') is not True:
        return output('INCONCLUSIVE', ['approved plan must cover four gates and require independence'])
    ids = report.get('required_cases')
    if not isinstance(ids, list) or not all(isinstance(k,str) for k in ids) or len(ids)!=len(cases) or set(ids)!=set(cases) or report.get('independence_required') is not True:
        return output('NO-GO', ['report altered approved case set or independence requirement'])
    # Legacy aggregation is internal: a GO here is never the public result.
    old = aggregate(report)
    rows = report.get('results')
    if not isinstance(rows,list) or len(rows)>upstream.MAX_CHECKS:
        return output('INCONCLUSIVE', ['invalid results'])
    checks=[]; seen=set(); problems=[]; missing=[]
    for row in rows:
        if not isinstance(row,dict) or not isinstance(row.get('case_id'),str):
            return output('INCONCLUSIVE', ['invalid result row'])
        k=row['case_id']
        if k not in cases or k in seen:
            return output('NO-GO', ['duplicate or unregistered case: '+k])
        seen.add(k)
        status=row.get('status')
        if not isinstance(status,str) or status not in {'PASS','FAIL','BLOCK','NOT_RUN','INCONCLUSIVE'}:
            return output('INCONCLUSIVE', ['invalid result status: '+k])
        if row.get('artifact_sha')!=artifact_sha:
            missing.append(k+': stale version'); continue
        if status=='PASS' or status=='FAIL':
            if row.get('executed') is not True or type(row.get('exit_code')) is not int or not 0<=row['exit_code']<=255 or not sha(row.get('evidence_sha')) or not isinstance(row.get('evidence_path'),str) or not row['evidence_path']:
                problems.append(k+': claimed execution lacks evidence/exit code'); continue
            checks.append({'id':k,'dimension':cases[k],'result':status.lower(), 'executed':True,'exit_code':row['exit_code'],'evidence_path':row['evidence_path'],'evidence_sha256':row['evidence_sha']})
        else:
            missing.append(k+': '+status)
    missing.extend(k+': not reported' for k in cases if k not in seen)
    # Validate every available executed row, even if other rows are missing.
    complete = old['verdict']=='GO' and not problems and not missing and len(checks)==len(cases)
    lower={'schema_version':'1.0','task_id':plan.get('task_id'),'objective':plan.get('objective'), 'status':'completed' if complete else 'unverified','attempts':report.get('attempts'),'max_attempts':plan.get('max_attempts'),'blockers':[], 'checks':checks}
    try:
        if evidence_root is None or not evidence_root.is_dir():
            return output('INCONCLUSIVE',['approved evidence root unavailable'])
        validated=upstream.validate(lower,evidence_root)
    except (OSError,ValueError,TypeError,RuntimeError) as exc:
        return output('INCONCLUSIVE',['evidence verifier execution failed: '+type(exc).__name__])
    mechanical=validated['verdict']
    if problems or mechanical=='invalid':
        return output('NO-GO',problems+validated.get('findings',[]),mechanical)
    if old['verdict']=='NO-GO':
        return output('NO-GO',old['reasons'],mechanical)
    if not complete or mechanical!='evidence_consistent':
        return output('INCONCLUSIVE',missing+old['reasons'],mechanical)
    return output('INCONCLUSIVE',['all mechanical checks consistent; independent reviewer must authenticate execution, plan approval and customer outcome before release'],mechanical,True,artifact_sha=artifact_sha,plan_sha=plan_sha)


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('report',type=Path)
    p.add_argument('--plan',type=Path)
    p.add_argument('--plan-sha',help='independently recorded, pre-approved SHA256 of plan bytes')
    p.add_argument('--artifact',type=Path,help='approved final artifact file (e.g. ZIP)')
    p.add_argument('--evidence-root',type=Path)
    args=p.parse_args(argv)
    try:
        if not all((args.plan,args.plan_sha,args.artifact,args.evidence_root)):
            out=output('INCONCLUSIVE',['approved plan, plan digest, artifact and evidence root required'])
        else:
            actual_plan=digest(args.plan)
            if actual_plan!=args.plan_sha:
                out=output('NO-GO',['approved plan digest mismatch'])
            else:
                out=decide(upstream.load_report(args.report),upstream.load_report(args.plan),actual_plan,digest(args.artifact),args.evidence_root)
    except (OSError,ValueError,TypeError,RuntimeError) as exc:
        out=output('INCONCLUSIVE',['could not read/parse input: '+type(exc).__name__])
    print(json.dumps(out,ensure_ascii=False))
    return {'GO':0,'NO-GO':1,'INCONCLUSIVE':2}[out['verdict']]

if __name__=='__main__':
    sys.exit(main())
