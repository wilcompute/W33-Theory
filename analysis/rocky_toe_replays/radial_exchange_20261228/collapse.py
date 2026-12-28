"""Run the nonlocal Hamiltonian with a local forward and backward scan."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import numpy as np
import json, io

def test(exe,n,a,T,f):
    raw=sp.check_output([str(exe),str(n),str(a),str(T),str(f)])
    t,M,N,r,S=np.loadtxt(io.BytesIO(raw),skiprows=1,delimiter=',').T
    assert np.all(N>0)
    i=np.argmin(N)
    return dict(n=n,amp=a,dt_over_h=f,initial_M=M[0],max_relative_drift=max(abs(M/M[0]-1)),
                low_N=N[i],low_t=t[i],low_radius=r[i],
                sample=[[t[j],N[j],r[j],S[j]] for j in range(0,len(t),32)])
with TemporaryDirectory() as tmp:
    exe=Path(tmp)/'ev'
    sp.run(['g++','-std=c++17','-O3',str(Path(__file__).with_name('evolution.cpp')),'-o',str(exe)],check=True)
    rows=[test(exe,n,a,32,.25) for a in (.30,.50) for n in (512,1024,2048)]
    rows.extend([test(exe,1024,.5,32,.125),test(exe,4096,.5,32,.25)])
    assert rows[2]["sample"][-1][1]>.9 and rows[-1]["low_N"]<.005
    assert max(z["max_relative_drift"] for z in rows)<1e-6
    print(json.dumps(rows,indent=2))
