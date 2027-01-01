"""Portable replay of eight research verifiers."""
import json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
names=("causalvac","collectivespin","compactbound","defects","e6351","recipclock","temporalwitness","volumecode")
def compare(a,b,path="$"):
    # The rational compact certificates depend on the independently chosen
    # positive numerical proxy and tree. Compare the physical responses;
    # independently require positive certified gap, narrow interval and
    # strictly positive two-frequency Jensen bound on both runs.
    if path.startswith("$.results[") and isinstance(a,dict) and "transformed_spectral_test" in a:
        for row in (a,b):
            assert row["ground_lower"]<=row["ground_upper"]<row["second_lower"]
            assert row["tree_gap"]>0 and row["ground_vector_error"]<1e-6
            sp=row["transformed_spectral_test"]
            assert 0<sp["m1_lower"]<=sp["m1_upper"]
            assert 0<sp["transformed_variance_lower"]<=sp["transformed_variance_upper"]
            for z in row["response"]:
                assert z["lower"]<=z["direct"]<=z["upper"] and 0<=z["upper"]-z["lower"]<1e-5
        for k in ("shape","dimension","lambda_curl","ground_lower","ground_upper"):compare(a[k],b[k],f"{path}.{k}")
        for i,(x,y) in enumerate(zip(a["response"],b["response"])):
            for k in ("nu","estimate","direct","normalized_field_norm"):compare(x[k],y[k],f"{path}.response[{i}].{k}")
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
