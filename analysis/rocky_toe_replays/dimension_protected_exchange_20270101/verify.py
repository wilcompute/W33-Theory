"""Portable replay of eight research verifiers."""
import json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
names=("diagonalphoton","dimselect","foamclock","metricinfluence","neutralroute","orientationcode","orientationgates","skyreroute")
def compare(a,b,path="$"):
    # Static Hessian finite differences are independently compared with the
    # analytic Kubo/seagull value. The roundoff residual itself is not an
    # invariant and need not match bit-for-bit across LAPACK implementations.
    if path.startswith("$.static[") and isinstance(a,dict) and "finite_difference" in a:
        assert a.keys()==b.keys()
        for row in (a,b):
            assert abs(row["finite_difference"]-row["predicted"])<6e-7, (path,row)
            assert abs(row["error"]-abs(row["finite_difference"]-row["predicted"]))<1e-12
        for k in a:
            if k not in ("finite_difference","error"):
                compare(a[k],b[k],f"{path}.{k}")
        return
    # Adaptive Lanczos early termination depends on floating-point roundoff.
    # Its iteration count is diagnostic, not a physical invariant.
    # The max entry of the small-frequency slope error within a degenerate
    # nullspace depends on basis choice. The verifier asserts the original
    # 1e-4 bound; require it independently on both platforms.
    if path.endswith(".linear_error"):
        assert 0 <= a < 1e-4 and 0 <= b < 1e-4, (path,a,b)
        return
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
    for n,(p,f,g) in jobs.items():
        rc=p.wait();f.close();g.close()
        if rc:raise RuntimeError((n,rc,(tmp/f"{n}.err").read_text()))
    for n in names:
        j=tmp/f"{n}.json"
        got=json.loads(j.read_text() if j.exists() else (tmp/f"{n}.out").read_text())
        expected=json.loads((src/f"{n}.json").read_text())
        compare(expected,got)
        print(n,"PASS","exact JSON" if expected==got else "numeric tolerance",flush=True)
