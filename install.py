#!/usr/bin/env python3
"""Install MADS in an existing project without overwriting conflicting files."""
import argparse
from pathlib import Path
import shutil
import sys

ROOT=Path(__file__).resolve().parent

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('target',type=Path);p.add_argument('--dry-run',action='store_true')
    a=p.parse_args();target=a.target.resolve()
    if target==ROOT:print('Already in MADS repository.');return 0
    if target.is_relative_to(ROOT) or ROOT.is_relative_to(target):
        print('Choose a separate project directory.',file=sys.stderr);return 2
    files=[f for base in ('.cursor','studio','scripts') for f in (ROOT/base).rglob('*') if f.is_file() and '__pycache__' not in f.parts]
    conflicts=[]
    for f in files:
        dest=target/f.relative_to(ROOT)
        if not dest.resolve().is_relative_to(target) or dest.is_symlink() or dest.exists() and (not dest.is_file() or dest.read_bytes()!=f.read_bytes()):conflicts.append(str(dest))
    ignore=target/'.gitignore'
    if ignore.is_symlink() or not ignore.resolve().is_relative_to(target) or ignore.exists() and not ignore.is_file():conflicts.append(str(ignore))
    if conflicts:
        print('Installation refused; existing conflicting files:\n'+'\n'.join(conflicts),file=sys.stderr);return 2
    if not a.dry_run:
        for f in files:
            dest=target/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
            if not dest.exists():shutil.copy2(f,dest)
        content=ignore.read_text(encoding='utf-8') if ignore.exists() else ''
        if '.mads/' not in content.splitlines():ignore.write_text(content.rstrip('\n')+'\n# MADS private state\n.mads/\n',encoding='utf-8')
    print(f'{"Would install" if a.dry_run else "Installed"} {len(files)} files in {target}. Existing files preserved. Open project in Cursor and invoke /mads.');return 0
if __name__=='__main__':sys.exit(main())
