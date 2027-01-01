"""Portable replay of eight research verifiers."""
import json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
names=("clockunwrap","constraintclock","coxeter","e6mixed","heightgap","mediatorprotect","recordvariance","transferphoton")
def compare(a,b,path="$"):
    # Independent seeded MC can differ slightly between library versions.
    # Require consistency with the analytic variance on each replay.
    if path.startswith("$.rows[") and isinstance(a,dict) and "empirical" in a:
        for row in (a,b):
            assert abs(row["empirical"]/row["variance"]-1)<.025,(path,row)
            assert abs(row["conditional_average"]/row["variance"]-1)<.015,(path,row)
        for k in a:
            if k not in ("empirical","conditional_average"):compare(a[k],b[k],f"{path}.{k}")
        return
    # Relative error of a sixth-order tiny gap divides LAPACK eigenvalue
    # roundoff by a number as small as 4.7e-8. Verify the diagnostic from
    # the independently checked energies rather than compare its amplification.
    if path.startswith("$.parent[") and isinstance(a,dict) and "leading_gap" in a:
        for row in (a,b):
            assert abs(row["relative_error"]-abs(row["gap"]-row["leading_gap"])/row["leading_gap"])<1e-12
        for k in a:
            if k!="relative_error":compare(a[k],b[k],f"{path}.{k}")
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
    for n,(p,f,g) in jobs.items():
        rc=p.wait();f.close();g.close()
        if rc:raise RuntimeError((n,rc,(tmp/f"{n}.err").read_text()))
    for n in names:
        j=tmp/f"{n}.json"
        got=json.loads(j.read_text() if j.exists() else (tmp/f"{n}.out").read_text())
        expected=json.loads((src/f"{n}.json").read_text())
        compare(expected,got)
        print(n,"PASS","exact JSON" if expected==got else "numeric tolerance",flush=True)
