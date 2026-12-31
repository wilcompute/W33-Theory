#!/usr/bin/env python3
"""Replay all eight independent certificates with numeric tolerance across BLAS variants."""
import json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
names=("gravity","clock","photon","process","chiral","gauge","monogamy","repair_speed")
writes={"photon","monogamy","repair_speed"}
def compare(a,b,path="$"):
    if isinstance(a,bool) or isinstance(b,bool):
        assert a==b,path
    elif isinstance(a,(int,float)) and isinstance(b,(int,float)):
        if isinstance(a,int) and isinstance(b,int): assert a==b,path
        else: assert math.isclose(a,b,rel_tol=1e-7,abs_tol=1e-9),(path,a,b)
    elif isinstance(a,list):
        assert isinstance(b,list) and len(a)==len(b),path
        for i,(x,y) in enumerate(zip(a,b)):compare(x,y,f"{path}[{i}]")
    elif isinstance(a,dict):
        assert isinstance(b,dict) and a.keys()==b.keys(),path
        for k in a:compare(a[k],b[k],f"{path}.{k}")
    else: assert a==b,(path,a,b)
with tempfile.TemporaryDirectory() as tmp:
    tmp=Path(tmp)
    for name in names:
        shutil.copy(src/f"{name}.py",tmp/f"{name}.py")
        env={**os.environ,"OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1"}
        out=subprocess.run([sys.executable,"-B",str(tmp/f"{name}.py")],cwd=tmp,env=env,capture_output=True,text=True,check=True)
        got=json.loads((tmp/f"{name}.json").read_text() if name in writes else out.stdout)
        expected=json.loads((src/f"{name}.json").read_text())
        compare(got,expected)
        print(name, "PASS", "exact JSON" if got==expected else "numeric tolerance",flush=True)
