"""Selection rules, heavy exchange and canonically projected down/lepton Yukawa test."""
import json
from pathlib import Path
from itertools import product
import numpy as np
import sympy as s
def read(path):return json.loads(Path(__file__).with_name(path).read_text())
def selection():
    allowed=[]
    for N in range(2,25):
        for R,m in product([0,1],range(N)):
            # Neutral Higgs, all matter m, superpotential 2R
            if (2*m-2*R)%N:continue
            if all((k*m-2*R)%N for k in [0,1,3,4]):allowed.append([N,R,m])
    assert allowed[0]==[3,1,1] and all(R for _,R,_ in allowed)
    # Require an even group with odd matter and universal SU3-SU2 anomalies.
    # Complete matter multiplets cancel in the difference. Higgsinos give -1 to A2.
    viable=[(N,m) for N,R,m in allowed if not N%2 and m%2 and 2%(N//2)==0]
    assert viable==[(4,1),(4,3)]
    # Same-chirality matter currents source only charge-zero triplets.
    a,b,c,d=s.symbols('a b c d')
    M=s.Matrix([[0,a],[b,0]])
    assert M.inv()[0,0]==0
    assert s.simplify((M+s.diag(c,d)).inv()[0,0]-d/(c*d-a*b))==0
    return allowed

def run():
    t=read('toe_20261217_standard_flats.json')
    L=read('toe_20261217_cubic_oscillator.json')['lines']
    raw=read('toe_20261216_cubic_memory.json')
    signs=[x for q,x in zip(raw['blocks'],raw['signs']) if 27 in q]
    angle=next(v['angle'] for v in read('toe_20261217_trapping.json')['finite'] if v['T']==.02)
    phases=np.pi+np.array([-angle,0,angle])
    vals=[]
    for U,F,gaps in zip(t['phase_lifts_times_30'],t['charges'],t['gaps']):
        C=signs*np.exp(1j*(np.array(U)@phases/30))
        for y,gap in zip(F,gaps):
            y=np.array(y)
            for V in ([1.,1.],[1.,.2+.3j]):
                n=np.flatnonzero(y==0)
                mass=np.zeros((27,27),complex)
                for l,c in zip(L,C):
                    for j,z in zip(n,V):
                        if j in l:
                            a,b=[k for k in l if k!=j]
                            mass[a,b]=mass[b,a]=z*c
                vectors={}
                for i in np.flatnonzero((y==3)|(y==-2)):
                    a,b=np.flatnonzero(mass[i])
                    vectors[a]=mass[i,b]/np.linalg.norm(V)
                    vectors[b]=-mass[i,a]/np.linalg.norm(V)
                # Select a quark component and the two H_d sites it couples to
                q=next(i for i in range(27) if y[i]==1)
                e=int(np.flatnonzero(y==6)[0])
                down={}
                lepton={}
                for l,c in zip(L,C):
                    if q in l and -3 in y[l]:
                        h=next(i for i in l if y[i]==-3)
                        j=next(i for i in l if y[i]==2)
                        down[h]=c*vectors[j]
                for h in down:
                    for l,c in zip(L,C):
                        if e in l and h in l:
                            j=next(i for i in l if i not in (e,h))
                            lepton[h]=c*vectors[j]
                W=np.array([list(down.values()),[lepton[i] for i in down]])
                x=phases[np.array(gap,bool)]
                p=abs(2*np.prod(V)*np.sin((x[0]-x[1])/2))/np.linalg.norm(V)**2
                assert np.allclose(np.diag(W@W.conj().T),1)
                assert abs(abs(np.linalg.det(W))-p)<1e-10
                if V[1]==1.:vals.append(p)
    return dict(assignments=len(vals),angles=phases.tolist(),determinants=sorted(set(round(x,9) for x in vals)),
                selection=selection())
if __name__=='__main__':
    result=run()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
