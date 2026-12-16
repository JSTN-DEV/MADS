#!/usr/bin/env python3
"""MADS local single-writer ledger. No model calls, daemon, or publication."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import uuid

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / '.mads'
ROSTER = ROOT / 'studio/roster.json'
GATES = ROOT / 'studio/gates.json'


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write('\n')
        name = f.name
    os.replace(name, path)


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    raise ValueError(msg)


def ident(prefix):
    return prefix + '-' + uuid.uuid4().hex[:12]


def initial():
    if not (STATE / 'project.json').exists():
        save(STATE / 'project.json', read(ROOT / 'studio/templates/project.json'))
    if not (STATE / 'ledger.json').exists():
        save(STATE / 'ledger.json', {'tasks': {}, 'references': {}, 'gates': {}, 'events': [], 'stop': False})
    for folder in ('references/files', 'evidence', 'meetings', 'decisions', 'employees', 'legal', 'design', 'messages'):
        (STATE / folder).mkdir(parents=True, exist_ok=True)
    for role in read(ROSTER):
        path = STATE / 'employees' / role['id'] / 'learnings.md'
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('# Project-specific learning\n\nNo verified learning recorded yet.\n', encoding='utf-8')


def event(s, kind, **data):
    s['events'].append({'at':now(),'type':kind,**data})


def persist(s):
    save(STATE / 'ledger.json', s)


def out(v):
    print(json.dumps(v, indent=2, ensure_ascii=False))


def local_file(name):
    p = Path(name)
    p = (ROOT / p).resolve() if not p.is_absolute() else p.resolve()
    if not p.is_file():
        fail(f'File not found: {name}')
    return p


def evidence(name):
    p = local_file(name)
    if not p.is_relative_to(ROOT.resolve()):
        fail('Evidence must be within the project; copy authorized evidence first.')
    return {'path': str(p.relative_to(ROOT)), 'sha256': digest(p)}


def verify_evidence(items):
    if not items:
        return False
    try:
        return all(evidence(x['path'])['sha256'] == x['sha256'] for x in items)
    except (ValueError, OSError):
        return False


def role_ids():
    return {r['id'] for r in read(ROSTER)}


def get_role(name):
    if name not in role_ids():
        fail('Unknown employee: ' + name)
    return name


def invalidate(s, names, reason):
    for name in names:
        if name in s['gates']:
            s['gates'][name]['status'] = 'stale'
            s['gates'][name]['stale_reason'] = reason
    event(s, 'gates-invalidated', gates=list(names), reason=reason)


def image_evidence(items):
    return any(Path(x['path']).suffix.lower() in {'.png','.jpg','.jpeg','.webp','.gif'} for x in items)


def safe_scope(s):
    p = Path(s)
    if p.is_absolute() or '..' in p.parts or not p.parts or p.parts[0] in {'.mads','.git','.cursor','studio','scripts'}:
        fail('Use a relative implementation path outside MADS control files.')
    return p.as_posix().rstrip('/')


def overlap(a, b):
    return a == b or a.startswith(b + '/') or b.startswith(a + '/')


def task(s, tid):
    if tid not in s['tasks']:
        fail('Unknown task: ' + tid)
    return s['tasks'][tid]


def ref(s, rid):
    if rid not in s['references']:
        fail('Unknown reference: ' + rid)
    return s['references'][rid]


def ref_valid(r):
    return r['status'] == 'approved' and verify_evidence([r['file'], r['analysis']])


def parser():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='cmd', required=True)
    for c in ('init','status','roster'):
        sub.add_parser(c)
    q=sub.add_parser('task-add');q.add_argument('--employee',required=True);q.add_argument('--title',required=True);q.add_argument('--acceptance',required=True);q.add_argument('--depends',nargs='*',default=[]);q.add_argument('--scope',nargs='*',default=[]);q.add_argument('--refs',nargs='*',default=[])
    q=sub.add_parser('task-ready');q.add_argument('id')
    q=sub.add_parser('task-start');q.add_argument('id');q.add_argument('--handle',required=True)
    q=sub.add_parser('task-finish');q.add_argument('id');q.add_argument('--status',choices=['completed','blocked','needs_revision'],required=True);q.add_argument('--result',required=True);q.add_argument('--note',required=True)
    q=sub.add_parser('task-stop');q.add_argument('id');q.add_argument('--reason',required=True)
    q=sub.add_parser('task-stopped');q.add_argument('id');q.add_argument('--confirmation',required=True)
    q=sub.add_parser('stop');q.add_argument('--reason',required=True)
    q=sub.add_parser('resume');q.add_argument('--reason',required=True)
    q=sub.add_parser('ref-add');q.add_argument('file');q.add_argument('--origin',required=True);q.add_argument('--screens',nargs='+',required=True);q.add_argument('--fidelity',choices=['pending','exact','adapt','inspiration'],default='pending');q.add_argument('--rights',required=True);q.add_argument('--employees',nargs='+',required=True)
    q=sub.add_parser('ref-approve');q.add_argument('id');q.add_argument('--analysis',required=True);q.add_argument('--decision',required=True);q.add_argument('--fidelity',choices=['exact','adapt','inspiration'],required=True)
    q=sub.add_parser('ref-change');q.add_argument('old');q.add_argument('new');q.add_argument('--reason',required=True)
    q=sub.add_parser('record');q.add_argument('--kind',choices=['meeting','message','decision','coaching','learning','incident'],required=True);q.add_argument('--employee',required=True);q.add_argument('--file',required=True);q.add_argument('--note',required=True)
    q=sub.add_parser('gate');q.add_argument('name',choices=list(read(GATES)));q.add_argument('--reviewer',required=True);q.add_argument('--revision',required=True);q.add_argument('--status',choices=['passed','failed','blocked'],required=True);q.add_argument('--evidence',nargs='*',default=[]);q.add_argument('--note',required=True);q.add_argument('--score',type=int);q.add_argument('--major-defects',type=int);q.add_argument('--review-task');q.add_argument('--refs',nargs='*',default=[])
    q=sub.add_parser('invalidate');q.add_argument('gates',nargs='+',choices=list(read(GATES)));q.add_argument('--reason',required=True)
    q=sub.add_parser('release-check');q.add_argument('--revision',required=True)
    q=sub.add_parser('check-run');q.add_argument('--label',required=True);q.add_argument('--timeout',type=int,default=300);q.add_argument('command',nargs=argparse.REMAINDER)
    return p


def execute(a):
    if a.cmd == 'roster':
        out(read(ROSTER));return 0
    initial()
    s = read(STATE / 'ledger.json')
    if a.cmd == 'init':
        out({'state':str(STATE),'roles':len(role_ids()),'note':'Local ledger initialized. No agents launched.'});return 0
    if a.cmd == 'status':
        out({'stop_requested':s['stop'],'tasks':s['tasks'],'references':s['references'],'gates':s['gates'],'note':'Recorded state only; reconcile with live Cursor host. No daemon.'});return 0
    if a.cmd == 'task-add':
        employee=get_role(a.employee)
        for d in a.depends: task(s,d)
        for r in a.refs: ref(s,r)
        tid=ident('task')
        s['tasks'][tid]=dict(id=tid,employee=employee,title=a.title,acceptance=a.acceptance,depends=a.depends,scope=[safe_scope(x) for x in a.scope],refs=a.refs,status='queued',attempts=0)
        event(s,'task-added',task=tid);persist(s);out(s['tasks'][tid]);return 0
    if a.cmd in {'task-ready','task-start'}:
        t=task(s,a.id)
        if s['stop'] or t['status'] not in {'queued','needs_revision','blocked','stopped'}:fail('Task cannot start in current state.')
        if any(task(s,d)['status']!='completed' for d in t['depends']):fail('Dependencies not complete.')
        if any(not ref_valid(ref(s,r)) and not (t['employee'] in {'visual-researcher','creative-director','ux-designer','ui-designer','oss-ip-specialist'} and not t['scope'] and ref(s,r)['status']=='pending' and verify_evidence([ref(s,r)['file']])) for r in t['refs']):fail('Required reference pending, changed or invalid.')
        project=read(STATE/'project.json');active=[x for x in s['tasks'].values() if x['status'] in {'running_reported','stop_requested'}]
        if len(active)>=project['studio']['max_parallel']:fail('Parallel task limit reached.')
        if t['attempts']>=1+project['studio']['max_revision_cycles']:fail('Correction limit reached; escalate to founder.')
        if any(overlap(x,y) for other in active for x in t['scope'] for y in other['scope']):fail('Active task file scope overlaps.')
        if a.cmd=='task-ready':
            out({'id':a.id,'ready':True,'note':'Dispatch preflight only; no worker started.'});return 0
        t.update(status='running_reported',handle=a.handle,started=now(),attempts=t['attempts']+1)
        event(s,'dispatch-reported',task=a.id,handle=a.handle);persist(s);out(t);return 0
    if a.cmd == 'task-finish':
        t=task(s,a.id)
        if t['status']!='running_reported':fail('No active reported dispatch or stop requested.')
        result=evidence(a.result)
        t.update(status=a.status,result=result,note=a.note,finished=now())
        event(s,'task-finished-reported',task=a.id,status=a.status,result=result);persist(s);out(t);return 0
    if a.cmd == 'task-stop':
        t=task(s,a.id)
        if t['status']!='running_reported':fail('No running task to stop.')
        t['status']='stop_requested';event(s,'task-stop-requested',task=a.id,reason=a.reason);persist(s);out(t);return 0
    if a.cmd == 'task-stopped':
        t=task(s,a.id)
        if t['status']!='stop_requested':fail('No pending stop.')
        t['status']='stopped';event(s,'host-stop-reported',task=a.id,confirmation=a.confirmation);persist(s);out(t);return 0
    if a.cmd in {'stop','resume'}:
        s['stop']=a.cmd=='stop';event(s,a.cmd,reason=a.reason)
        if s['stop']:
            for t in s['tasks'].values():
                if t['status']=='running_reported':t['status']='stop_requested'
        persist(s);out({'stop_requested':s['stop'],'note':'Ledger only. Use host cancellation/checkpoint and verify stop.'});return 0
    if a.cmd=='ref-add':
        src=local_file(a.file)
        for name in a.employees:get_role(name)
        if src.suffix.lower() not in {'.png','.jpg','.jpeg','.webp','.gif','.bmp','.tiff','.pdf','.svg','.mp4','.mov'}:fail('Unsupported reference file type.')
        rid=ident('ref');dest=STATE/'references/files'/(rid+src.suffix.lower());shutil.copyfile(src,dest)
        r=dict(id=rid,file=evidence(str(dest)),origin=a.origin,screens=a.screens,fidelity=a.fidelity,rights=a.rights,employees=a.employees,status='pending',created=now())
        s['references'][rid]=r;invalidate(s,['design-plan','design','quality'],'New reference '+rid);event(s,'reference-added',id=rid);persist(s);out(r);return 0
    if a.cmd=='ref-approve':
        r=ref(s,a.id)
        if r['status']!='pending':fail('Only pending references may be approved; add new version instead.')
        if not verify_evidence([r['file']]):fail('Reference file changed.')
        analysis=evidence(a.analysis)
        if Path(analysis['path']).suffix.lower()!='.json':fail('Use the reference-analysis JSON template.')
        data=read(ROOT/analysis['path'])
        if data.get('reference_id')!=a.id or data.get('inspected') is not True or not any(data.get('observations',{}).values()) or not data.get('required_anchors') and a.fidelity!='inspiration':fail('Reference analysis must record actual inspection, ID and required anchors.')
        r.update(status='approved',analysis=analysis,decision=a.decision,fidelity=a.fidelity,approved_at=now())
        event(s,'reference-approved-reported',id=a.id,decision=a.decision);persist(s);out(r);return 0
    if a.cmd=='ref-change':
        old,new=ref(s,a.old),ref(s,a.new)
        if a.old==a.new or old['status']=='superseded':fail('Invalid replacement.')
        old.update(status='superseded',superseded_by=a.new);new['supersedes']=a.old
        invalidate(s,['design-plan','design','quality'],'Reference changed: '+a.reason)
        for t in s['tasks'].values():
            if a.old in t['refs'] and t['status']=='running_reported':t['status']='stop_requested'
            elif a.old in t['refs'] and t['status']=='completed':t['status']='needs_revision'
        event(s,'reference-changed',old=a.old,new=a.new,reason=a.reason);persist(s);out(new);return 0
    if a.cmd=='record':
        get_role(a.employee);item=evidence(a.file);event(s,a.kind,employee=a.employee,evidence=item,note=a.note);persist(s);out(item);return 0
    if a.cmd=='invalidate':
        invalidate(s,a.gates,a.reason);persist(s);return 0
    if a.cmd=='gate':
        if a.reviewer not in read(GATES)[a.name]:fail('Reviewer not authorized for this gate.')
        ev=[evidence(f) for f in a.evidence];review=None
        if a.status=='passed':
            if s['stop'] or not ev or not a.review_task:fail('Pass requires evidence, completed real review task and no studio stop.')
            review=task(s,a.review_task)
            if review['employee']!=a.reviewer or review['status']!='completed' or not verify_evidence([review['result']]):fail('Review task missing, incomplete, wrong employee or evidence changed.')
            if any(review['employee']==task(s,d)['employee'] for d in review['depends']):fail('Reviewer cannot review own dependency.')
            if a.name in {'design','design-plan'}:
                active_refs={rid for rid,r in s['references'].items() if r['status']!='superseded'}
                if not active_refs.issubset(set(a.refs)) or any(not ref_valid(ref(s,r)) for r in a.refs):fail('Reference coverage or approval missing.')
            if a.name=='design' and (a.score is None or not 90<=a.score<=100 or a.major_defects!=0 or not image_evidence(ev)):
                fail('Design pass requires 90–100, zero major/critical defects and actual screenshot file evidence.')
        g=dict(status=a.status,revision=a.revision,reviewer=a.reviewer,evidence=ev,note=a.note,review_task=a.review_task,refs=a.refs,score=a.score,major_defects=a.major_defects,at=now())
        s['gates'][a.name]=g;event(s,'gate-decision',gate=a.name,**g);persist(s);out(g);return 0
    if a.cmd=='release-check':
        blockers=[]
        if s['stop']:blockers.append('Studio stop requested.')
        if any(t['status'] in {'running_reported','stop_requested','blocked','needs_revision'} for t in s['tasks'].values()):blockers.append('Active, blocked or unresolved revision tasks exist.')
        for name in read(GATES):
            g=s['gates'].get(name,{})
            if g.get('status')!='passed' or g.get('revision')!=a.revision or not verify_evidence(g.get('evidence',[])):blockers.append(name+': missing/current evidence not passing')
            elif not g.get('review_task') or task(s,g['review_task'])['status']!='completed' or not verify_evidence([task(s,g['review_task'])['result']]):blockers.append(name+': review evidence invalid')
        if any(not ref_valid(r) for r in s['references'].values() if r['status']!='superseded'):blockers.append('Reference approval or integrity missing.')
        out({'revision':a.revision,'local_gate':'blocked' if blockers else 'record-check-passed','blockers':blockers,'note':'Not a legal opinion, proof of independent agent execution, device verification, or publication permission.'});return 1 if blockers else 0
    if a.cmd=='check-run':
        command=a.command[1:] if a.command and a.command[0]=='--' else a.command
        if not command or not 1<=a.timeout<=3600:fail('Provide an explicit command and timeout 1–3600 seconds.')
        if s['stop']:fail('Studio stop requested.')
        # Explicit local command, no shell. Host permissions still apply. Never pass secrets in args.
        try:
            proc=subprocess.run(command,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=a.timeout,check=False)
            code,raw=proc.returncode,proc.stdout
        except subprocess.TimeoutExpired as e:
            code,raw=124,(e.stdout or b'')+b'\nMADS timeout\n'
        except OSError as e:
            code,raw=127,str(e).encode()
        path=STATE/'evidence'/(ident('check')+'.log');path.write_bytes(raw)
        info=dict(label=a.label,command=command,exit_code=code,output=evidence(str(path)),at=now())
        event(s,'local-check-executed',**info);persist(s);out(info);return 0 if code==0 else 1
    fail('Unknown command.')


def main():
    try:
        return execute(parser().parse_args())
    except (ValueError, OSError, KeyError, TypeError) as e:
        print('MADS: '+str(e),file=sys.stderr);return 2


if __name__=='__main__':
    sys.exit(main())
