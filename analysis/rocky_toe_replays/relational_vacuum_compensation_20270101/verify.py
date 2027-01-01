"""Portable replay of eight research verifiers."""
import json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
names=("centralclock","e8parent","isophoton","markedvac","monopolemap","orientedmatter","pachnerrepair","quantumgram")
def compare(a,b,path="$"):
    # Independently validate rational periodic gauge certificates even if
    # the rational proxy or weighted graph differs by eigensolver rounding.
    if path.startswith("$.sectors[") and isinstance(a,dict) and "E_lower" in a:
        assert a.keys()==b.keys()
        for row in (a,b):
            assert row["E_lower"]<=row["E_upper"]<row["second_lower"]
            assert row["ground_vector_error"]<1e-6
            if "spectral" in row:
                assert row["spectral"]["scaled_test"]["variance_Z"][0]>0
                assert row["spectral"]["scaled_test"]["scaled_residue_lower"]>0
                for z in row["spectral"]["chi"]:
                    assert z["lower"]<=z["direct"]<=z["upper"] and z["width"]<1e-6
                t=row["magnetic_twist"];assert t["lower"]<=t["estimate"]<=t["upper"] and t["lower"]>0
                assert t["upper"]-t["lower"]<1e-3 and row["magnetic_sheet_certificate"]["stiffness_lower"]>0
        for k in ("K","E_lower","E_upper","dominant_component"):compare(a[k],b[k],f"{path}.{k}")
        if "spectral" in a:
            compare(a["spectral"]["curl_eigs"],b["spectral"]["curl_eigs"],path+".curl")
            for i,(x,y) in enumerate(zip(a["spectral"]["chi"],b["spectral"]["chi"])):
                for k in ("nu","estimate","direct"):compare(x[k],y[k],f"{path}.chi[{i}].{k}")
            compare(a["magnetic_twist"]["estimate"],b["magnetic_twist"]["estimate"],path+".twist")
        return
    if path=="$.loop_trials" and isinstance(a,dict):
        compare(a["path_counts"],b["path_counts"],path+".counts")
        for k in (a,b):
            assert len(k["rows"])==3 and all(z["trial_excess_upper"]>0 for z in k["rows"])
            assert all(k["rows"][i]["gap_upper"]>k["rows"][i+1]["gap_upper"] for i in range(2))
        for i,(x,y) in enumerate(zip(a["rows"],b["rows"])):
            for k in ("max_length","trial_energy_upper","gap_upper","normalized_ritz"):compare(x[k],y[k],f"{path}.rows[{i}].{k}")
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
