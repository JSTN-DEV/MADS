#!/usr/bin/env python3
"""Run real local checks in a disposable project; never launch or impersonate agents."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def main():
    with tempfile.TemporaryDirectory(prefix='mads-demo-') as tmp:
        project = Path(tmp) / 'DemoApp'
        subprocess.run([sys.executable, str(ROOT / 'install.py'), str(project)], check=True)
        def run(*args, expected=0):
            p = subprocess.run([sys.executable, str(project/'scripts/mads.py'), *args], cwd=project, text=True, capture_output=True)
            if p.returncode != expected:
                raise RuntimeError(f'Unexpected exit {p.returncode}: {p.stdout}\n{p.stderr}')
            return json.loads(p.stdout) if p.stdout.strip() else p.stderr.strip()
        print('\n01 / Initialize:', run('init')['note'])
        ok = run('check-run', '--label', 'demo-pass', '--', sys.executable, '-c', 'print("Demo check passed")')
        bad = run('check-run', '--label', 'demo-fail', '--', sys.executable, '-c', 'raise SystemExit(4)', expected=1)
        print('02 / Executed checks: exit', ok['exit_code'], 'and', bad['exit_code'])
        ref = project / 'home.svg'
        ref.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100"><rect width="100" height="100" fill="#182231"/></svg>', encoding='utf-8')
        entry = run('ref-add', 'home.svg', '--origin', 'original demo fixture', '--screens', 'home', '--fidelity', 'exact', '--rights', 'demo-created', '--employees', 'ui-designer', 'design-auditor')
        print('03 / Reference registered:', entry['status'])
        task = run('task-add', '--employee', 'android-engineer', '--title', 'Implement home', '--acceptance', 'Approved reference', '--scope', 'app/home', '--refs', entry['id'])
        print('04 / Dependent task:', run('task-ready', task['id'], expected=2))
        result = run('release-check', '--revision', 'demo-001', expected=1)
        print('05 / Release:', result['local_gate'], f"({len(result['blockers'])} blockers)")
        print('\nDemo complete. No native agents were launched or reported as running. Temporary project removed.')

if __name__ == '__main__':
    main()
