"""Chirality-selective strong-coupling Wilson mirror-wall relocation.
Standalone NumPy verifier; local interaction projection is justified in chiral.md.
Coordinates ordered plus-orbitals then minus-orbitals, each with two spins.
"""
import numpy as np, itertools, json, math
from collections import defaultdict
rng=np.random.default_rng(6012026)
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def normal_block(L,M):
    # Minus columns j=0,...,L-2. Each column couples plus j and j+1.
    D=np.zeros((L,L-1))
    for j in range(L-1): D[j,j]=M;D[j+1,j]=-1
    return D
def full_block(L,M):
    D=np.zeros((L,L))
    for j in range(L):D[j,j]=M
    for j in range(L-1):D[j+1,j]=-1
    return D
def H_from_D(D,p):
    n,m=D.shape
    s=np.einsum('i,ijk->jk',np.sin(p),sig)
    return np.block([[np.kron(np.eye(n),s),np.kron(D,np.eye(2))],
                     [np.kron(D.T,np.eye(2)),-np.kron(np.eye(m),s)]])
def kernel(L,M):
    if abs(M)<=1:
        f=M**np.arange(L)
    else:
        f=M**(-np.arange(L-1,-1,-1,dtype=float))
    return f/np.linalg.norm(f)
def predict(L,p):
    M=3-np.cos(p).sum(); s=np.linalg.norm(np.sin(p)); vals=[-s,s]
    for j in range(1,L):
        E=np.sqrt(s*s+M*M+1-2*M*np.cos(np.pi*j/L));vals.extend([-E,-E,E,E])
    return np.sort(vals)
checks=0;max_spec=0.;max_kernel=0.;max_project=0.;node_rows=[];max_commutator_remainder=0.;spectral_concentration=[]
for L in [4,8,16,32]:
    for p in list(itertools.product([0.,np.pi],repeat=3))+list(rng.uniform(-np.pi,np.pi,(99,3))):
        p=np.array(p); M=3-np.cos(p).sum();M=max(0,M)
        D=normal_block(L,M);H=H_from_D(D,p);f=kernel(L,M)
        ev=np.linalg.eigvalsh(H)
        max_spec=max(max_spec,float(np.max(abs(ev-predict(L,p)))))
        max_kernel=max(max_kernel,float(np.linalg.norm(D.T@f)))
        # The clipped block is actual restriction of the free Wilson matrix
        # deleting its final minus chiral doublet.
        H0=H_from_D(full_block(L,M),p)
        max_project=max(max_project,float(np.max(abs(H-H0[:-2,:-2]))))
        e,u=np.linalg.eigh(np.einsum('i,ijk->jk',np.sin(p),sig))
        for k in [0,1]:
            # d^dagger creates clipped plus eigenmode; free commutator residual
            # has support exclusively on removed final minus spinor.
            v=np.r_[np.kron(f,u[:,k]),np.zeros(2*L)]
            b=np.r_[np.zeros(4*L-2),u[:,k]]
            residual=H0@v-e[k]*v-M*f[-1]*b
            max_commutator_remainder=max(max_commutator_remainder,float(np.linalg.norm(residual)))
        E2=np.linalg.eigvalsh(f.reshape(1,L)@f.reshape(L,1))[0]
        assert abs(E2-1)<1e-12
        checks+=1
        if np.max(abs(np.sin(p)))<1e-10:
            k=int(round(np.sum(p)/np.pi))
            orient=(-1)**k # relative Weyl chirality determinant
            row=dict(L=L,trim=[int(round(x/np.pi)) for x in p],M=float(M),orientation=orient,
                     physical_wall_weight=float(f[0]**2),interacting_wall_weight=float(f[-1]**2),
                     zero_mode_count=int(np.sum(abs(ev)<1e-10)),
                     first_nonzero=float(np.min(abs(ev[abs(ev)>1e-9]))),
                     coupling_to_removed_mode=float(abs(M*f[-1])))
            assert row["zero_mode_count"]==2
            node_rows.append(row)
assert max(max_spec,max_kernel,max_project,max_commutator_remainder)<1e-11
for L in [4,8,16,32]:
    for p in [np.array([r,0,0]) for r in [.1,.3,.6,1.,1.5]]+[np.array([.4,.4,.4])]:
        M=3-np.cos(p).sum(); eps=float(np.linalg.norm(np.sin(p))); f=kernel(L,M);g=abs(M*f[-1]);tol=.01
        spectral_concentration.append(dict(L=L,p=p.tolist(),M=float(M),energy=eps,residual=float(g),tail_bound_at_0_01=min(1.,float(g*g/tol**2))))
for L in [4,8,16,32]:
    assert sum(r["orientation"] for r in node_rows if r["L"]==L)==0
# For comparison, deleting both spin doublets of the last layer moves the original
# minus mirror one layer inwards at M=0.
full_layer_rows=[]
for L in [4,8,16,32]:
    H=H_from_D(full_block(L-1,0),np.zeros(3));vals,v=np.linalg.eigh(H)
    full_layer_rows.append(dict(L=L,zero_modes=int(np.sum(abs(vals)<1e-10))))
    assert full_layer_rows[-1]["zero_modes"]==4
# General projector obstruction: delete any rank-one orbital direction lying in
# either chirality at a TRIM, leaving an odd orbital space. Chiral anticommutation
# and SU(2) imply at least one spin-degenerate zero.
max_random_min=0.;random_checks=0
for L in [4,8,16]:
    for p in itertools.product([0.,np.pi],repeat=3):
        M=3-np.cos(p).sum()
        D=full_block(L,M);orb=np.block([[np.zeros((L,L)),D],[D.T,np.zeros((L,L))]])
        for sector in [0,1]:
            for _ in range(4):
                d=rng.normal(size=L)+1j*rng.normal(size=L)
                # Complete orthonormal basis with d as first column.
                U,_=np.linalg.qr(np.column_stack([d,rng.normal(size=(L,L-1))+1j*rng.normal(size=(L,L-1))]))
                kept=np.zeros((2*L,2*L-1),complex)
                if sector==0:
                    kept[:L,:L-1]=U[:,1:];kept[L:,L-1:]=np.eye(L)
                else:
                    kept[:L,:L]=np.eye(L);kept[L:,L:]=U[:,1:]
                Hp=kept.conj().T@orb@kept
                v=np.linalg.eigvalsh(Hp)
                max_random_min=max(max_random_min,float(np.min(abs(v))))
                random_checks+=1
assert max_random_min<1e-11
# Exact neutral many-body degeneracy of zero modes after clipping. Each of the
# five charged species has two spin modes per TRIM. Negative band filling carries
# zero net charge (same level counts per species and sum q=0).
q=(-9,-5,-1,7,8)
def neutral_count(n):
    d={(0,0):1}
    for charge in q:
        out=defaultdict(int)
        for (c,b),w in d.items():
            for k in range(n+1):out[c+k*charge,(b+k)%2]+=w*math.comb(n,k)
        d=out
    return {"even":str(d[0,0]),"odd":str(d[0,1]),"total":str(d[0,0]+d[0,1])}
# m=-1 means at p=0 disconnection is exact even at finite atomic coupling.
# Finite-volume strong-coupling error: beta=||H_free|| (bounded here by the
# sum of one-body absolute eigenvalues for all flavors and momenta), atomic gap
# delta=2sqrt2-2. If R delta>2beta, all low eigenvalues differ from PVP
# by at most beta^2/(R delta-2beta) by Schur complement/min-max.
bounds=[]
for L in [2,4,8]:
    B=0
    for p in itertools.product([0.,np.pi],repeat=3):
        M=3-np.cos(p).sum()
        ev=np.linalg.eigvalsh(H_from_D(full_block(L,M),np.array(p)))
        B+=sum(abs(ev))*5
    gap=2*math.sqrt(2)-2
    for R in [1e5,1e7,1e9]:
        if R*gap>2*B:bounds.append(dict(L=L,R=R,beta_bound=float(B),eigen_error_bound=float(B*B/(R*gap-2*B))))
print(json.dumps(dict(spectrum_checks=checks,max_eigenvalue_residual=max_spec,
                    max_null_vector_residual=max_kernel,max_projection_residual=max_project,max_commutator_remainder=max_commutator_remainder,spectral_concentration=spectral_concentration,
                    trim_nodes=node_rows,full_layer_comparator=full_layer_rows,
                    random_projector_checks=random_checks,max_random_zero_residual=max_random_min,
                    desired_node_neutral_fock=neutral_count(2),all_eight_nodes_neutral_fock=neutral_count(16),
                    finite_volume_strong_coupling_bounds=bounds),indent=2))
