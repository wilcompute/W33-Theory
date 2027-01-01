"""Portable replay of eight research verifiers."""
import json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
names=("compensatinghiggs","extraexchange","ladderphase","photonlimit","realvac","scalableclock","toruscensus","volpachner")
def compare(a,b,path="$"):
    # Rational posterior bounds depend on the floating initial eigenvector/solve.
    # Check each certificate independently, and compare invariant physical estimates.
    if path.startswith("$.finite[") and isinstance(a,dict) and "scaled_test" in a:
        for row in (a,b):
            assert row["ground_lower"]<=row["ground_upper"]<row["second_lower"]
            assert row["tree_gap"]>0 and row["ground_vector_error"]<1e-6
            sp=row["scaled_test"]
            assert 0<sp["variance_Z"][0]<=sp["variance_Z"][1]
            assert .5<sp["guaranteed_weight"]<=1 and sp["scaled_residue_lower"]>0
            for z in row["response"]:
                assert z["lower"]<=z["direct"]<=z["upper"] and 0<=z["upper"]-z["lower"]<1e-5
        for k in ("shape","dimension","lambda_curl","ground_lower","ground_upper"):compare(a[k],b[k],f"{path}.{k}")
        for i,(x,y) in enumerate(zip(a["response"],b["response"])):
            for k in ("nu","estimate","direct"):compare(x[k],y[k],f"{path}.response[{i}].{k}")
        return
    # The exactly dark null source has a numerical central gap obtained
    # by taking a square root of an eigensolver residual.  Independently
    # require the null diagnostic to be below its roundoff scale.
    if path=="$.null.gap":
        assert 0<=a<2e-7 and 0<=b<2e-7,(path,a,b)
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
