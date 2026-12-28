"""Reproduce checks without overwriting tracked references."""
import subprocess
import sys
from pathlib import Path

for name in ('census','cells','shear','barrier','repair','fourth','ultraviolet',
             'returns','volume','horizon','cone','visitors','direct','algebra'):
    if name in ('visitors','direct','algebra') and '--full' not in sys.argv:
        continue
    subprocess.run([sys.executable,'-B',name+'.py'],cwd=Path(__file__).resolve().parent,
                   check=True,stdout=subprocess.DEVNULL)
    print(name,'passed',flush=True)
