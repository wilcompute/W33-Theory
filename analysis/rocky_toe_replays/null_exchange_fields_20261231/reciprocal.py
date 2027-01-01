"""3D Z2 cube with physical SU3-singlet tree/cotree trion; scipy/numpy.
Run python reciprocal.py. All flux states solve exact parity Gauss.
"""
import itertools as it
from pathlib import Path
import json
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply

verts=list(it.product(range(2),repeat=3))
edges=[(a,b) for a,b in it.combinations(range(8),2) if sum(x!=y for x,y in zip(verts[a],verts[b]))==1]
axes=[next(i for i in range(3) if verts[a][i]!=verts[b][i]) for a,b in edges]
masks=[]
for dim in range(3):
    for side in range(2):
        masks.append(sum(1<<i for i,(a,b) in enumerate(edges) if verts[a][dim]==verts[b][dim]==side))
assert len(masks)==6 and np.bitwise_xor.reduce(masks)==0
# Boundary of electric bits, exact parity: static opposite charge at origin.
sectors={}
for e in range(1<<len(edges)):
    b=0
    for i,(u,v) in enumerate(edges):
        if e>>i&1:b^=(1<<u)|(1<<v)
    sectors.setdefault(b,[]).append(e)
assert len(sectors)==128 and set(map(len,sectors.values()))=={32}
bs=list(it.combinations_with_replacement(range(16),3)); ix={x:i for i,x in enumerate(bs)}
oc=np.array([np.bincount(b,minlength=16) for b in bs])
Ns=oc.reshape(-1,8,2).sum(-1)
charges=np.array([sum((int(n)&1)<<i for i,n in enumerate(N))^1 for N in Ns])
fields=np.array([sectors[c] for c in charges])
fidx=[{e:k for k,e in enumerate(r)} for r in fields]
dim=len(bs)*32
E=np.array([int(e).bit_count() for e in fields.flat])
BIND=np.repeat(-np.sum(Ns*(Ns-1),axis=1)/2,32)
MIX=np.repeat(np.sum(oc[:,::2]*oc[:,1::2],axis=1),32)
loc=np.repeat(Ns,32,axis=0)
faces=[]
for mask in masks:
    idx=np.array([32*i+fidx[i][e^mask] for i in range(len(bs)) for e in fields[i]])
    assert np.array_equal(idx[idx],np.arange(dim))
    faces.append(idx)
def cube(angles):
    X=np.array([[0,1],[1,0]]); Z=np.diag([1,-1])
    W=[np.cos(angles[0])*np.eye(2)-1j*np.sin(angles[0])*X,np.cos(angles[1])*np.eye(2)-1j*np.sin(angles[1])*Z,np.eye(2)]
    rr=[];cc=[];dd=[];checks=0
    for i,b in enumerate(bs):
        n=oc[i]
        for j,((u,v),ax) in enumerate(zip(edges,axes)):
            for source,target,mat in [(u,v,W[ax]),(v,u,W[ax].conj().T)]:
                for f in range(2):
                    p=2*source+f
                    if n[p]==0:continue
                    for g in range(2):
                        q=2*target+g;amp=-mat[g,f]*np.sqrt(n[p]*(n[q]+1))
                        if abs(amp)<1e-13:continue
                        c=list(b);c.remove(p);c.append(q);k=ix[tuple(sorted(c))]
                        for m,e in enumerate(fields[i]):
                            e2=e^(1<<j);assert e2 in fidx[k]
                            rr.append(32*k+fidx[k][e2]);cc.append(32*i+m);dd.append(amp)
                            checks+=1
    H=coo_matrix((dd,(rr,cc)),shape=(dim,dim)).tocsr()
    delta=H-H.getH();assert delta.nnz==0 or np.max(abs(delta.data))<1e-13
    return H,W,checks
def start(v,f,signmask):
    b=ix[(2*v+f,)*3];x=np.zeros(dim,dtype=complex)
    x[32*b:32*b+32]=[(-1)**int(e&signmask).bit_count()/np.sqrt(32) for e in fields[b]]
    return x
def obs(x):
    prob=abs(x)**2
    return dict(E=float(prob@E),N_source=float(prob@loc[:,0]),N_target=float(prob@loc[:,6]),trion_on_target=float(prob[loc[:,6]==3].sum()),all_colocated=float(prob[np.max(loc,axis=1)==3].sum()),W=[float(np.vdot(x,x[idx]).real) for idx in faces])
def main():
    # Independent physical CAR comparison of symmetric reduction for 4 orbitals × 3 colors.
    nOrb=4; ferm=list(it.combinations(range(12),3)); fb={x:i for i,x in enumerate(ferm)}
    sym=list(it.combinations_with_replacement(range(nOrb),3))
    J=np.zeros((len(ferm),len(sym)))
    # In color-major order (one particle each), uniform symmetric orbital assignment
    # corresponds to wedge with totally antisymmetric color via full CAR ordering.
    for i,b in enumerate(sym):
        perms=set(it.permutations(b))
        for p in perms:J[fb[tuple(4*c+p[c] for c in range(3))],i]=1/np.sqrt(len(perms))
    rng=np.random.default_rng(42);h=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));h=h+h.conj().T
    F=np.zeros((len(ferm),len(ferm)),complex)
    for i,b in enumerate(ferm):
        for src in b:
            color=src//4
            rest=list(b);sign=(-1)**rest.index(src);rest.remove(src)
            for dst in range(4*color,4*color+4):
                if dst in rest:continue
                row=tuple(sorted(rest+[dst]));sgn=(-1)**row.index(dst)
                F[fb[row],i]+=h[dst%4,src%4]*sign*sgn
    R=np.zeros((len(sym),len(sym)),complex)
    for i,b in enumerate(sym):
        for p in set(b):
            for q in range(4):
                c=list(b);c.remove(p);c.append(q)
                R[sym.index(tuple(sorted(c))),i]+=h[q,p]*np.sqrt(b.count(p)*(b.count(q)+1-int(p==q)))
    car=np.max(abs(F@J-J@R));assert car<1e-12
    # Target xy diagonal (1,1,0) = vertex6. Put sign on one edge of the xy face at z=0.
    target=verts.index((1,1,0));assert target==6
    sign=1<<edges.index((0,4))
    neg=[(-1)**int(m&sign).bit_count() for m in masks]
    tests=[];rows=[];checks=0
    # Plaquettes induce honest dynamical flux flips (in electric basis).
    rr=np.concatenate(faces);cc=np.tile(np.arange(dim),6)
    M=coo_matrix((-np.ones(len(rr)),(rr,cc)),shape=(dim,dim)).tocsr()
    for angles in [(0.,0.),(np.pi/4,np.pi/4)]:
        H,W,c=cube(angles);checks+=c
        for signmask in [0,sign]:
            x=start(0,0,signmask)
            assert all(abs(a-(-1)**int(m&signmask).bit_count())<1e-12 for a,m in zip(obs(x)['W'],masks))
            y=x.copy()
            for n in range(6):
                y=H@y
                if n<5:assert np.linalg.norm(y[loc[:,target]==3])<1e-12
            phases= -1 if signmask else 1
            # First path via x then y sees sign on origin x edge.
            B=phases*W[1]@W[0]+W[0]@W[1]
            exact=[]
            for f in range(2):
                coeff=np.vdot(start(target,f,signmask),y)
                expected=90*B[f,0]**3
                assert abs(coeff-expected)<1e-10
                exact.append([float(coeff.real),float(coeff.imag)])
            # Also mixed flavor target: full target norm =90^2 ||B e0||^6
            expected2=90**2*np.linalg.norm(B[:,0])**6
            measured2=np.linalg.norm(y[loc[:,target]==3])**2
            assert abs(measured2-expected2)<1e-8
            tests.append(dict(angles=angles,negative_flux=bool(signmask),target_order6_amplitude=exact,total_order6_squared=measured2))
            # Magnetic vacuum sector is conserved only at zero electric penalty.
            for electric in [0.,.65]:
                # actual interacting 3D finite evolution, no effective trion projection.
                A=.6*H+diags(2*BIND+.7*MIX+electric*E)+.35*M
                time=1.7
                y=expm_multiply(-1j*time*A,x)
                r=obs(y);r.update(angles=angles,electric=electric,negative_flux=bool(signmask),norm=float(np.vdot(y,y).real))
                # reciprocal current: derivative from E/N operators vs directed constituent hops.
                dy=-1j*A@y; dyhop=-1j*.6*H@y
                n_dot=2*np.vdot(y,loc[:,target]*dy).real
                current=2*np.vdot(y,loc[:,target]*dyhop).real
                e_dot=2*np.vdot(y,E*dy).real
                e_matter=2*np.vdot(y,E*dyhop).real
                e_magnetic=2*np.vdot(y,E*(-1j*.35*M@y)).real
                assert abs(n_dot-current)<1e-12 and abs(e_dot-e_matter-e_magnetic)<1e-12
                r.update(target_current=float(current),electric_derivative=float(e_dot),matter_electric_derivative=float(e_matter),magnetic_electric_derivative=float(e_magnetic))
                if electric==0:assert max(abs(a-b) for a,b in zip(r['W'],obs(x)['W']))<1e-11
                assert abs(r['norm']-1)<1e-11
                rows.append(r)
    return dict(status='PASS',fermion_modes=48,singlet_dimension=len(bs),physical_dimension=dim,links=len(edges),plaquettes=len(masks),checks=checks,car_intertwiner_residual=car,negative_flux_signs=neg,leading=tests,dynamics=rows)
if __name__=='__main__':
    result=main()
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
