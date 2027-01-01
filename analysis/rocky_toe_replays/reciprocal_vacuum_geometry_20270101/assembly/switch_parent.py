"""Actual finite RK and bare-switch graph Hamiltonian controls.
Numerical two-sheet checks; all-N proofs live in README.md.
"""
import itertools as it
import json
from pathlib import Path
import numpy as np
from annealed import permutations, CHORDS, energy

def main():
    rows=[];states=[]
    bs=list(it.product(range(2),repeat=len(CHORDS)))
    index={b:i for i,b in enumerate(bs)}
    for b in bs:
        p=permutations(2)
        for j,x in zip(CHORDS,b):
            if x:p[j]=p[j][::-1]
        e,_=energy(p);states.append(e)
    E=np.asarray(states);d=len(E)
    edges=[]
    L=np.zeros((d,d))
    for b,i in index.items():
        for k in range(len(CHORDS)):
            c=list(b);c[k]^=1;j=index[tuple(c)]
            if i<j:edges.append((i,j));L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
    el=np.linalg.eigvalsh(L);assert abs(el[0])<1e-12 and abs(el[1]-2)<1e-12
    for beta in (0.,1.,4.,16.,64.,256.):
        H=np.zeros((d,d));w=np.exp(-beta*(E-E.min()));psi=np.sqrt(w/w.sum())
        for i,j in edges:
            wi,wj=w[i],w[j]
            x=wi/(wi+wj);y=wj/(wi+wj);z=np.sqrt(x*y)
            H[i,i]+=y;H[j,j]+=x;H[i,j]-=z;H[j,i]-=z
        e,V=np.linalg.eigh(H);res=float(np.linalg.norm(H@psi))
        assert e[0]>-1e-12 and e[1]>0 and res<1e-12 and abs(abs(psi@V[:,0])-1)<1e-10
        rows.append(dict(beta=beta,ground_residual=res,gap=float(e[1]),disconnected_probability=float(psi[0]**2)))
    uniform=np.ones(d)/np.sqrt(d);bare=[]
    for J in (.01,.02,.031625,.04,.1,.5,1):
        H=J*L+np.diag(E);e,V=np.linalg.eigh(H)
        v=V[:,0];overlap=float((uniform@v)**2)
        assert e[0]<np.mean(E)+1e-10
        den=2*J+E.min()-np.mean(E)
        bound=float(min(1.,np.var(E)/den**2)) if den>0 else 1.
        assert 1-overlap<=bound+1e-10
        bare.append(dict(J=J,uniform_fidelity=overlap,orthogonal_weight_bound=bound,
                         gap=float(e[1]-e[0]),disconnected_probability=float(v[0]**2)))
    out=dict(two_sheet_graph_dimension=d,edges=len(edges),bare_L_gap=float(el[1]),
             RK_controls=rows,bare_controls=bare)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(out)
if __name__=='__main__':main()
