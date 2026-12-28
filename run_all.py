from pathlib import Path
import json
import subprocess
import sys

root=Path(__file__).resolve().parent
for label in ['starter','trial','reference']:
    r=subprocess.run([sys.executable,'-I','-B','tests/verify.py',label],cwd=root,timeout=60)
    report=json.loads((root/'reports'/(label+'.json')).read_text(encoding='utf8'))
    expected=1 if label=='starter' else 0
    if r.returncode!=expected or report['exit']!=expected or (label=='starter' and not report['blocking']):
        raise SystemExit('Unexpected result '+label)
print('All local variants reproduced')
