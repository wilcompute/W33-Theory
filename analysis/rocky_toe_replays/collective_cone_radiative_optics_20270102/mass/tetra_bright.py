"""Integer tetrahedral exchange selects a single sqrt(10) Dirac velocity channel."""
from pathlib import Path
from itertools import product
import json, math
import numpy as np
from collective_dimer import dimer, low
I=np.eye(2); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
G=[np.kron(X,p)for p in (X,Y,Z)]; beta=np.kron(Z,I); eye4=np.eye(4)
K=np.ones((4,4))-np.eye(4);B=np.kron(K,X)+np.kron(np.eye(4),Z)
lam,V=np.linalg.eigh(B); b=V[:,-1]
C=math.sqrt(10); expected=np.array([-C]+[-math.sqrt(2)]*3+[math.sqrt(2)]*3+[C])
assert max(abs(lam-expected))<1e-14
assert np.linalg.norm(B@B-np.kron(K@K+np.eye(4),I))==0
u=np.ones(4)/2
assert np.linalg.norm(np.kron(np.outer(u,u),I)@b-b)<1e-14
P=np.outer(b,b.conj())
# Every Wilson directional hop is a rank-two norm-one partial isometry.
h=[-(beta+1j*g)/2 for g in G]
for H in h:
    assert max(abs(np.linalg.svd(H,compute_uv=False)-[1,1,0,0]))<1e-14
    assert np.linalg.norm(H@H.conj().T@H-H)<1e-14
# The target is simply B tensored with the ordinary finite-range Wilson operator;
# each pair/self term is X/Z tensored with one partial-isometry hop, singular norm one.
for mat in (X,Z):
    for H in h:assert abs(np.linalg.norm(np.kron(mat,H),2)-1)<1e-14

def operator(k):
    k=np.asarray(k); H=sum((np.sin(q)*g+(1-np.cos(q))*beta)for g,q in zip(G,k))
    mass=2*sum(1-np.cos(k))+2*sum((1-np.cos(k[i]))*(1-np.cos(k[j]))for i in range(3)for j in range(i+1,3))
    assert np.linalg.norm(H@H-mass*eye4)<1e-12
    return H, math.sqrt(max(0,mass))

def full(S,p,k):
    t=S**(-p);m=-S//7;T=t*math.sqrt((S-m)*(S+m+1))
    A,w=operator(k)
    # −B selects the single tetrahedral bright mode. Shift by C I merely sets its energy zero.
    sel=np.kron(C*np.eye(8)-B,eye4)
    D0=np.eye(32);D1=np.kron(B,A)
    H=np.block([[sel,T*D0,np.zeros_like(D0)],[T*D0,sel,D0],[np.zeros_like(D0),D0,sel+t*D1]])
    W=np.kron(np.eye(3),np.kron(b.reshape(8,1),eye4)) # bright subspace dimension 12
    Hbright=np.block([[np.zeros((4,4)),T*eye4,np.zeros((4,4))],[T*eye4,np.zeros((4,4)),eye4],[np.zeros((4,4)),eye4,t*C*A]])
    assert np.linalg.norm(H@W-W@Hbright)<1e-13
    vals=np.linalg.eigvalsh(H)
    expected=[]
    lowber=[]
    for la in lam:
      for a in (-w,-w,w,w):
        levels=np.linalg.eigvalsh(dimer(t,T,la*a))+C-la
        expected.extend(levels.tolist())
        if abs(la-C)>1e-10: lowber.extend(levels.tolist())
    residual=max(abs(vals-np.sort(expected)))
    assert residual<2e-13
    # All other internal flavor branches separated from bright middle-band zero.
    # (Strong valence/upper dimer bands still lie on either side of it.)
    dark_min=min(lowber)
    bright_low=low(t,T,C*w)
    return dict(S=S,p=p,k=list(k),bright_twice_positive=bright_low,
        dark_min_energy=dark_min,full_spectrum_residual=float(residual),
        c_f_exact=C*t*T*T/(1+T*T),c_g_leading=C*(48/49)*S*S*t**3)

def main():
    momentum=[]
    for L in (3,4,8,16):
      zero=0; minnon=1e100
      for idx in product(range(L),repeat=3):
        H,w=operator(2*np.pi*np.asarray(idx)/L)
        if w<1e-10:zero+=1
        else:minnon=min(minnon,w)
      assert zero==1
      momentum.append(dict(L=L,points=L**3,zero_nodes=zero,minimum_nonzero=minnon))
    rows=[full(S,p,k)for S in (7,14,28,56,112,224,448,896)for p in (1.4,1.7,1.9)
      for k in ((0.,0.,0.),(.03,.04,.05),(.6,.7,.8),(np.pi,np.pi,np.pi))]
    assert min(r['dark_min_energy'] for r in rows)>0
    tmax=7**(-1.4); Tmax=tmax*math.sqrt(8*7)
    # Across S>=7,p>=1.4, t and tL decrease (L²=(48/49)S²+(8/7)S).
    # ||D_W||<=6 from squared Wilson expression. Each dark block suffers at most
    # sqrt(1+T²)+6t|lambda| of downward shift, by triangle/Weyl.
    bound=min(C-la-math.sqrt(1+Tmax*Tmax)-6*tmax*abs(la)for la in (-C,-math.sqrt(2),math.sqrt(2)))
    assert bound>0 and min(r['dark_min_energy']for r in rows)>bound
    out=dict(all_momenta_dark_energy_lower_bound_for_S_ge_7_p_ge_1_4=bound,B_eigenvalues=lam.tolist(),B_squared_identity=True,selector_gap=C-math.sqrt(2),
      unit_partial_isometries=3,full_dimensions=96,scan=momentum,rows=rows,
      scope='Finite tetrahedral selector + spin-ladder dimer + Wilson target. Equal primitive weak t and strong Delta, exact common leading velocity with previous charged spin-wave photon comparator; supplied selector and X/Z wiring, one shared Gauss register, no full reciprocal spatial/chiral gauge theorem.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('verified',len(rows),sum(r['points']for r in momentum),'dark minimum',min(r['dark_min_energy'] for r in rows))
    print(rows[-1])
if __name__=='__main__':main()
