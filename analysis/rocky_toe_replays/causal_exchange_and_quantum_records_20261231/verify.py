"""Portable replay of eight research verifiers."""
import json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
names=("causality","clock","exchange","exchange_outer","space","photon","arithmetic","repair")
def compare(a,b,path="$"):
    # Adaptive Lanczos early termination depends on floating-point roundoff.
    # Its iteration count is diagnostic, not a physical invariant.
    if path.endswith(".Krylov_dimension"):
        assert isinstance(a,int) and isinstance(b,int) and 1 <= a <= 220 and 1 <= b <= 220,path
        return
    if isinstance(a,bool) or isinstance(b,bool): assert a==b,path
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
with tempfile.TemporaryDirectory() as t:
    tmp=Path(t)
    for n in names:
        shutil.copy(src/f"{n}.py",tmp/f"{n}.py")
    env={**os.environ,"OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1"}
    # Start independent replays concurrently.
    jobs={}
    for n in names:
        f=(tmp/f"{n}.out").open("w");g=(tmp/f"{n}.err").open("w")
        jobs[n]=(subprocess.Popen([sys.executable,"-B",str(tmp/f"{n}.py")],cwd=tmp,env=env,stdout=f,stderr=g),f,g)
    # Finish and close every child before comparing any output; Windows
    # cannot remove the replay directory while a child holds its streams.
    statuses={}
    for n,(p,f,g) in jobs.items():
        statuses[n]=p.wait();f.close();g.close()
    for n in names:
        rc=statuses[n]
        if rc:raise RuntimeError((n,rc,(tmp/f"{n}.err").read_text()))
        j=tmp/f"{n}.json"
        got=json.loads(j.read_text() if j.exists() else (tmp/f"{n}.out").read_text())
        expected=json.loads((src/f"{n}.json").read_text())
        compare(expected,got)
        print(n,"PASS","exact JSON" if expected==got else "numeric tolerance",flush=True)
