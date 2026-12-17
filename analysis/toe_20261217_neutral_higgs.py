"""Check the connected group, singlet-induced spectrum and projected cubic."""
import json
from pathlib import Path
import numpy as np
import sympy as s
from itertools import product
from sympy.matrices.normalforms import smith_normal_form

def run():
    def load(name):return json.loads(Path(__file__).with_name(name).read_text())
    b=load('toe_20261217_cubic_oscillator.json')
    d=load('toe_20261217_phase_flats.json')
    t=load('toe_20261217_standard_flats.json')
    raw=load('toe_20261216_cubic_memory.json')
    signs=np.array([v for k,v in zip(raw['blocks'],raw['signs']) if 27 in k])
    L=b['lines']
    A=np.array([[int(i in t) for i in range(27)] for t in L])
    eye=np.eye(27,dtype=int)
    Yset=set()
    codegree=[]
    phase=np.array([.14,1.6,-1.1])
    for flat,values,U,gaps in zip(d['sm'],t['charges'],t['phase_lifts_times_30'],t['gaps']):
        # One coroot per surviving pair. Each root string is a single step.
        h=[]
        for j in flat:
            v=sum(eye[k%27]-eye[k//27] for k in d['roots'][j])
            assert not np.any(A@v)
            h.append(v)
        H=np.array(h)
        a=np.flatnonzero((H@H.T!=0).sum(1)==3)
        i,=set(range(4))-set(a)
        assert len(a)==3
        weak=H[i]
        r,u=H[a[:2]]
        if r@u>0:u=-u
        color=(r+2*u)%3
        assert np.all(np.isin(weak,[-1,0,1]))
        c=signs*np.exp(1j*np.array(U)@phase/30)
        for y,gap in zip(values,gaps):
            y=np.array(y)
            if color[y==1][0]==2:color=(-color)%3
            assert np.array_equal(color,y%3) and np.array_equal(weak%2,y%2)
            assert not np.any(H@y)
            idx=tuple(map(int,np.flatnonzero(y==0)))
            Yset.add(idx)
            # D pair scenario. Complex VEVs in one Higgs 27, conjugate VEVs
            # in spectator copy. Evaluate the matter bilinear from the first.
            M=np.zeros((27,27),complex)
            v=np.array([1.+.1j,.31-.75j])
            for a0,sites in zip(c,L):
                for h0,z in zip(idx,v):
                    if h0 in sites:
                        k,l=[p for p in sites if p!=h0]
                        M[k,l]=M[l,k]=a0*z
            sig=np.linalg.svd(M,compute_uv=False)
            assert np.allclose(sig[:10],np.linalg.norm(v)) and max(sig[10:])<1e-10
            # Kernel vectors in the light down and lepton slots.
            light={}
            for p in np.flatnonzero((y==-2)|(y==3)):
                i0,j0=np.flatnonzero(abs(M[p])>0)
                light[i0]=M[p,j0]/np.linalg.norm(v)
                light[j0]=-M[p,i0]/np.linalg.norm(v)
            angle=phase[np.array(gap,dtype=bool)]
            expected=abs(2*v.prod()*np.sin((angle[0]-angle[1])/2))/(np.linalg.norm(v)**2)
            for q in np.flatnonzero(y==1):
                amp=sum(a0*np.prod([light[j] for j in sites if j!=q]) for a0,sites in zip(c,L)
                        if q in sites and all(i==q or i in light for i in sites))
                assert abs(abs(amp)-expected)<1e-10
            codegree.append(float(expected))
    for pair in Yset:
        Z=s.Matrix(np.vstack([A,eye[list(pair)]]))
        diag=smith_normal_form(Z,domain=s.ZZ).diagonal()
        assert len([v for v in diag if v])==23 and all(abs(v)<=1 for v in diag)
    kernel=[(a,b,c) for a,b,c in product(range(3),range(2),range(6))
            if all((2*a*(y%3)+3*b*(y%2)+c*y)%6==0 for y in range(-4,7))]
    assert len(kernel)==6
    return dict(central_kernel=kernel,neutral_pairs=len(Yset),checked=len(codegree),
                normalized_amplitudes=sorted(set(round(v,9) for v in codegree)))
if __name__=='__main__':
    result=run()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
