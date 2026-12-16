import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
class MadsTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.p=Path(self.tmp.name)/'project';self.p.mkdir()
        for d in ('scripts','studio'):shutil.copytree(ROOT/d,self.p/d)
        self.run_mads('init');(self.p/'report.txt').write_text('test fixture',encoding='utf-8')
    def tearDown(self):self.tmp.cleanup()
    def run_mads(self,*args,code=0):
        p=subprocess.run([sys.executable,str(self.p/'scripts/mads.py'),*args],capture_output=True,text=True)
        self.assertEqual(p.returncode,code,p.stdout+p.stderr)
        return json.loads(p.stdout) if p.stdout.strip() else None
    def add(self,employee='android-engineer',*args):
        return self.run_mads('task-add','--employee',employee,'--title','fixture','--acceptance','fixture',*args)['id']
    def finish(self,tid):
        self.run_mads('task-ready',tid);self.run_mads('task-start',tid,'--handle','test fixture (not actual dispatch)');self.run_mads('task-finish',tid,'--status','completed','--result','report.txt','--note','fixture')
    def test_roster_and_skills(self):
        roles=self.run_mads('roster');self.assertEqual(len(roles),50);ids={r['id'] for r in roles};self.assertEqual(len(ids),50)
        self.assertEqual(len(list((ROOT/'.cursor/agents').glob('*.md'))),49)
        self.assertEqual(len(list((ROOT/'.cursor/skills').glob('*/SKILL.md'))),17)
        for r in roles:
            self.assertTrue(set(r['partners'])<=ids)
            self.assertTrue(r['lead'] in ids or r['lead']=='founder')
            if r['id']!='studio-director':self.assertTrue((ROOT/'.cursor/agents'/('mads-'+r['id']+'.md')).exists())
    def test_dependencies_and_overlap(self):
        a=self.add('android-engineer','--scope','src');b=self.add('ios-engineer','--scope','src/a');c=self.add('code-reviewer','--depends',a)
        self.run_mads('task-ready',c,code=2);self.run_mads('task-start',a,'--handle','fixture');self.run_mads('task-ready',b,code=2)
        self.run_mads('task-finish',a,'--status','completed','--result','report.txt','--note','fixture');self.run_mads('task-ready',c)
    def test_stop(self):
        a=self.add();self.run_mads('task-start',a,'--handle','fixture');self.run_mads('stop','--reason','test');self.run_mads('task-finish',a,'--status','completed','--result','report.txt','--note','fixture',code=2)
        self.run_mads('task-stopped',a,'--confirmation','fixture');self.run_mads('resume','--reason','test');self.run_mads('task-ready',a)
    def test_reference(self):
        (self.p/'fixture.png').write_bytes(b'fixture only, not a real image')
        r=self.run_mads('ref-add','fixture.png','--origin','fixture','--screens','home','--rights','test','--employees','ui-designer')['id']
        t=self.add('android-engineer','--refs',r);self.run_mads('task-ready',t,code=2)
        v=self.add('visual-researcher','--refs',r);self.run_mads('task-ready',v)
        (self.p/'analysis.json').write_text(json.dumps({'reference_id':r,'inspected':True,'observations':{'layout':'fixture'},'required_anchors':['fixture']}),encoding='utf-8')
        self.run_mads('ref-approve',r,'--analysis','analysis.json','--decision','test fixture','--fidelity','exact');self.run_mads('task-ready',t)
        (self.p/'analysis.json').write_text('{}',encoding='utf-8');self.run_mads('task-ready',t,code=2)
    def test_gate_requires_independent_task_and_evidence(self):
        self.run_mads('gate','quality','--reviewer','qa-director','--revision','r1','--status','passed','--evidence','report.txt','--note','fixture',code=2)
        t=self.add('qa-director');self.finish(t)
        self.run_mads('gate','quality','--reviewer','qa-director','--revision','r1','--status','passed','--evidence','report.txt','--note','fixture','--review-task',t)
        self.run_mads('release-check','--revision','r1',code=1)
    def test_design_gate(self):
        t=self.add('design-auditor');self.finish(t)
        self.run_mads('gate','design','--reviewer','design-auditor','--revision','r1','--status','passed','--evidence','report.txt','--note','fixture','--review-task',t,'--score','100','--major-defects','0',code=2)
    def test_check_run(self):
        result=self.run_mads('check-run','--label','fixture','--',sys.executable,'-c','print(123)')
        self.assertEqual(result['exit_code'],0);self.assertEqual((self.p/result['output']['path']).read_text().strip(),'123')
        self.run_mads('check-run','--label','fail','--',sys.executable,'-c','raise SystemExit(4)',code=1)
    def test_installer(self):
        target=Path(self.tmp.name)/'install-target'
        def install():return subprocess.run([sys.executable,str(ROOT/'install.py'),str(target)],capture_output=True,text=True)
        self.assertEqual(install().returncode,0);self.assertEqual(install().returncode,0)
        self.assertTrue((target/'.cursor/skills/mads/SKILL.md').exists());self.assertIn('.mads/',(target/'.gitignore').read_text())
        (target/'studio/constitution.md').write_text('custom');self.assertEqual(install().returncode,2);self.assertEqual((target/'studio/constitution.md').read_text(),'custom')
if __name__=='__main__':unittest.main()
