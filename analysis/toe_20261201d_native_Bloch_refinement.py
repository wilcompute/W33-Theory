"""Native exact infinite-cover pairing paths, nonzero coarse Bloch refinement gap audit."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2';os.environ['OMP_NUM_THREADS']='2'
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201b_tree_weyl_measure.py'
exec(compile(f.read_text().split('rng=np.random.default_rng(12777)')[0],str(f),'exec'))
from scipy.linalg import eigvalsh
from collections import deque
vol=np.asarray(volts,int);F=np.kron(np.eye(80),g5)
# Exact transport paths in Z^3, not merely modulo2.
paths=[]
for ax in range(3):
    target=tuple(np.eye(3,dtype=int)[ax]);p=[]
    for v in range(80):
        src=(v,(0,0,0));dst=(v,target);prev={src:None};q=deque([src])
        while dst not in prev:
            assert q
            u,k=q.popleft()
            for w,e,s in adj[u]:
                v0=tuple(np.array(k)+s*vol[e]);z=(w,v0)
                if max(map(abs,v0))<=4 and z not in prev:prev[z]=((u,k),e,s);q.append(z)
        path=[];z=dst
        while z!=src:
            z,e,s=prev[z];path.append((e,s))
        p.append(path[::-1]);assert np.array_equal(sum(s*vol[e] for e,s in p[-1]),target)
    paths.append(p)
print('exact paths',[[min(map(len,p)),max(map(len,p))] for p in paths],flush=True)
def mats(ax,k,omega):
    n=320;fine=np.kron(np.eye(160),(41-m)*g5).astype(complex);coarse=np.kron(np.eye(80),(41-m)*g5).astype(complex)
    for c in [0,1]:
        for e,(v,w) in enumerate(ends):
            z=vol[e].copy() if e<160 else np.zeros(3,int);dest=(c+z[ax])%2;z[ax]=(c+z[ax])//2
            phase=np.exp(1j*(k@z+(omega if e>=160 else 0)))
            a=slice(4*(v+80*c),4*(v+80*c+1));b=slice(4*(w+80*dest),4*(w+80*dest+1));B=blocks[e]*phase
            fine[a,b]+=B;fine[b,a]+=B.conj().T
            if c==0:
                a=slice(4*v,4*(v+1));b=slice(4*w,4*(w+1));coarse[a,b]+=B;coarse[b,a]+=B.conj().T
    # W symmetric-antisymmetric local pair basis, constant in momentum.
    A=(fine[:n,:n]+fine[:n,n:]+fine[n:,:n]+fine[n:,n:])/2
    B=(fine[:n,:n]-fine[:n,n:]+fine[n:,:n]-fine[n:,n:])/2
    D=(fine[:n,:n]-fine[:n,n:]-fine[n:,:n]+fine[n:,n:])/2
    return np.block([[A,B],[B.conj().T,D]]),np.block([[coarse,np.zeros_like(F)],[np.zeros_like(F),F]])
rows=[]
# Nonzero momenta are deliberately tested rather than assuming zero-momentum alias bound extends.
for ax in range(3):
    for k,om in [(np.zeros(3),0.),(np.eye(3)[ax]*np.pi/2,0.),(np.eye(3)[ax]*np.pi,0.),(np.ones(3)*np.pi,0.),(np.array([.7,-1.2,2.1]),.6),(np.zeros(3),np.pi)]:
        A,B=mats(ax,k,om)
        gaps=[];inert=[]
        for t in np.linspace(0,1,9):
            ev=eigvalsh((1-t)*A+t*B,subset_by_index=[315,324],check_finite=False)
            gaps.append(float(min(abs(ev))));inert.append(bool(ev[4]<0<ev[5]))
        row=dict(axis=ax,k=k.tolist(),omega=om,gaps=gaps,balanced=inert)
        rows.append(row);print(json.dumps(row),flush=True)
out=dict(paths=paths,rows=rows,scope='Exact unit-deck transport paths on bounded search in infinite marked cover; all vertices verified displacement. Free nonzero coarse Bloch refinement samples (not uniform all-BZ proof); coarse c0 edge folding and symmetric pair map. No interacting chiral measure current.')
(root/'data/toe_20261201d_native_Bloch_refinement.json').write_text(json.dumps(out,indent=2)+'\n')
