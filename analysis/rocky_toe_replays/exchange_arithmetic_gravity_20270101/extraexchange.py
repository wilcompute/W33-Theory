"""Recursive oriented spin-singlet code: exact distances, access spans and level-2 readout."""
import itertools,json,math
import numpy as np
P=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
def kron(seq):
    x=np.array([[1.]])
    for a in seq:x=np.kron(x,a)
    return x

def swap(i,j):
    S=np.zeros((16,16))
    for a in range(16):
        b=[(a>>(3-k))&1 for k in range(4)];b[i],b[j]=b[j],b[i];k=sum(x<<(3-l) for l,x in enumerate(b));S[k,a]=1
    return S

def enc():
    s=np.array([0,1,-1,0])/np.sqrt(2)
    a=np.kron(s,s);b=np.zeros(16)
    for i,x in [(3,2),(12,2),(5,-1),(6,-1),(9,-1),(10,-1)]:b[i]=x/(2*np.sqrt(3))
    E=np.column_stack((a,b))
    assert np.max(abs(E.T@E-np.eye(2)))<1e-14
    return E

def pa_coeff(M):return np.array([np.trace(a@M).real/2 for a in P])
E=enc()
C=np.zeros((4,256))
for i,q in enumerate(itertools.product(range(4),repeat=4)):
    C[:,i]=pa_coeff(E.T@kron([P[j] for j in q])@E)
    nz=[x for x in q if x]
    w=len(nz)
    if w==1:assert np.max(abs(C[:,i]))<1e-14
    if w==2 and len(set(nz))>1: assert np.max(abs(C[:,i]))<1e-14
    if w==3:
        if len(set(nz))==3:
            assert abs(C[2,i])>.5 and np.max(abs(C[[0,1,3],i]))<1e-14
        else:assert np.max(abs(C[:,i]))<1e-14
    if w==4:assert abs(C[2,i])<1e-14
pair_axis={}
for i,j in itertools.combinations(range(4),2):
    v=pa_coeff(E.T@swap(i,j)@E)
    assert abs(v[0])<1e-14 and abs(v[2])<1e-14
    pair_axis[i,j]=v
axes=[pair_axis[0,j] for j in (1,2,3)]
for v,w in itertools.combinations(axes,2):assert abs(v@w+.5)<1e-14

# types: 0 scalar, 1-3 line, 4 real plane, 5 full.
B={0:np.eye(4)[:,:1],4:np.eye(4)[:,[0,1,3]],5:np.eye(4)}
for j,v in enumerate(axes,1):B[j]=np.column_stack((np.eye(4)[:,0],v))
pair_type={}
for k,v in pair_axis.items():
    pair_type[k]=1+int(np.argmax([abs(v@a) for a in axes]))
def rule(q):
    active=[i for i,t in enumerate(q) if t]
    if len(active)<2:return 0
    if len(active)==2:return pair_type[tuple(active)]
    for i in active:
        if q[i]!=5:continue
        for j,k in itertools.combinations([l for l in active if l!=i],2):
            if q[j]>=4 or q[k]>=4 or q[j]!=q[k]:return 5
    return 4

def projector(M):
    u,s,_=np.linalg.svd(M,full_matrices=False)
    d=int(np.count_nonzero(s>1e-9))
    return u[:,:d]@u[:,:d].T,d
def test_rule():
    rows=[];mx=0.
    for q in itertools.product(range(6),repeat=4):
        M=C@kron([B[t] for t in q])
        A,d=projector(M);v=rule(q);T,dd=projector(B[v])
        err=np.max(abs(A-T));mx=max(mx,err)
        assert d==dd and err<1e-12,(q,d,v,err)
        rows.append(v)
    return dict(patterns=len(rows),type_counts=np.bincount(rows,minlength=6).tolist(),maximum_projector_residual=mx)

def update(p):
    a,b,c,f=p[0],p[1],p[4],p[5];s=1-a
    aa=a**4+4*a**3*s;bb=2*a*a*s*s
    ff=sum(math.comb(4,k)*a**(4-k)*(s**k-(s-f)**k-k*f*3*b**(k-1)) for k in (3,4))
    cc=1-aa-3*bb-ff
    return np.array([aa,bb,bb,bb,cc,ff])
def explicit_update(p):
    out=np.zeros(6)
    for q in itertools.product(range(6),repeat=4):out[rule(q)]+=math.prod(p[list(q)])
    return out

def exact_access_levels():
    rows=[];pth=1-(1+np.sqrt(13))/6
    for p in [.01,.1,.2,.23,pth,.235,.25,.3,.5,.75]:
        # use explicit sums for stability near boundaries; use closed update checked independently
        v=np.array([1-p,0.,0.,0.,0.,p])
        r=[]
        for level in range(1,17):
            w=explicit_update(v)
            assert np.max(abs(w-update(v)))<1e-10
            v=w/w.sum()
            if level in [1,2,3,4,6,8,12,16]:r.append(dict(level=level,no_leak=float(v[0]),orientation_leak=float(v[5]),real_only=float(sum(v[1:5]))))
        rows.append(dict(p=float(p),steps=r))
    a=1-pth;s=pth;b=2*a*a*s*s
    derivative=sum(k*math.comb(4,k)*a**(4-k)*(s**(k-1)-3*b**(k-1)) for k in (3,4))
    assert 0<derivative<1
    return pth,derivative,rows

def contract(v,meas):
    for i,a in sorted(meas.items(),reverse=True):v=np.tensordot(np.conj(a),v,axes=(0,i))
    return v
def tr_red(v,full,active_remaining):
    keep=[active_remaining.index(i) for i in full]
    lose=[i for i in range(len(active_remaining)) if i not in keep]
    mat=v.transpose(keep+lose).reshape(2**len(keep),2**len(lose))
    return mat@mat.conj().T
def distance(q):
    a=(E[:,0]+1j*E[:,1])/np.sqrt(2);b=np.conj(a)
    full=[i for i,t in enumerate(q) if t==5];line=[i for i,t in enumerate(q) if 1<=t<=3]
    remaining=[i for i in range(4) if i not in line]
    eigs={i:np.linalg.eigh(sum(x*A for x,A in zip(axes[q[i]-1],P)))[1] for i in line}
    D=0
    for bit in itertools.product(range(2),repeat=len(line)):
        meas={i:eigs[i][:,b] for i,b in zip(line,bit)}
        ra=tr_red(contract(a.reshape((2,)*4),meas),full,remaining)
        rb=tr_red(contract(b.reshape((2,)*4),meas),full,remaining)
        D+=sum(abs(np.linalg.eigvalsh(ra-rb)))/2
    return D

def level2():
    # Polynomial counts of ALL leaf subsets, not sampled. The six leaf pair
    # supports yield two per oriented line; full child needs 3+ shares.
    weights={0:np.array([1,4]),1:np.array([0,0,2]),2:np.array([0,0,2]),3:np.array([0,0,2]),5:np.array([0,0,0,4,1])}
    access=np.zeros((17,6),dtype=np.int64);ds={};examples={}
    for q in itertools.product(weights,repeat=4):
        d=distance(q);tag=rule(q);assert (d>1e-12)==(tag==5)
        poly=np.array([1])
        for t in q:poly=np.convolve(poly,weights[t])
        p=np.pad(poly,(0,17-len(poly)))
        access[:,tag]+=p
        k=round(float(d),12)
        if k not in ds:ds[k]=np.zeros(17,dtype=np.int64);examples[k]=q
        elif sum(np.flatnonzero(weights[t])[0] for t in q)<sum(np.flatnonzero(weights[t])[0] for t in examples[k]):examples[k]=q
        ds[k]+=p
    assert sum(access.sum(axis=1))==2**16
    assert np.flatnonzero(access.sum(axis=1)-access[:,0])[0]==4
    assert np.flatnonzero(access[:,5])[0]==7
    assert access[7,5]==1152
    assert np.flatnonzero(ds[1.])[0]==9 and ds[1.][9]==256
    # raw dist averages with independent survival probability
    avg=[]
    for p in [.1,.2,.23,.25,.3,.5,.75,.9]:
        ww=np.array([p**k*(1-p)**(16-k) for k in range(17)])
        avg.append(dict(p=p,expected_trace_distance=sum(d*(v@ww) for d,v in ds.items()),orientation_access_probability=float(access[:,5]@ww),full_quantum_correction_for_loss=float(access[:,0]@ww)))
    # Independent actual 16-qubit encoded-vector calculation, one
    # representative of every distance bin; no intermediate channel assumption.
    E2=kron([E]*4)@E
    vp=(E2[:,0]+1j*E2[:,1])/np.sqrt(2);vm=np.conj(vp)
    dc=[]
    for d,q in sorted(examples.items()):
        keep=[]
        for i,t in enumerate(q):
            if t==0: continue
            if t==5:sel=[0,1,2]
            else:sel=list(next(k for k,u in pair_type.items() if u==t))
            keep += [4*i+j for j in sel]
        lost=[i for i in range(16) if i not in keep]
        a=vp.reshape([2]*16).transpose(keep+lost).reshape(2**len(keep),-1)
        b=vm.reshape([2]*16).transpose(keep+lost).reshape(2**len(keep),-1)
        if a.shape[0]<=2*a.shape[1]:
            ev=np.linalg.eigvalsh(a@a.conj().T-b@b.conj().T)
        else:
            M=np.column_stack((a,b));G=M.conj().T@M
            val,U=np.linalg.eigh(G);R=(U*np.sqrt(np.maximum(val,0)))@U.conj().T
            J=np.diag([1]*a.shape[1]+[-1]*b.shape[1]);ev=np.linalg.eigvalsh(R@J@R)
        dd=float(np.sum(abs(ev))/2)
        assert abs(dd-d)<1e-10,(d,dd,q)
        dc.append(dict(types=list(q),kept=len(keep),channel_bin=d,dense_trace_distance=dd))
    return dict(dense_checks=dc,access_counts=access.tolist(),readout_distance_counts={str(d):v.tolist() for d,v in sorted(ds.items())},averages=avg)

def cost():
    # Construct minimum supports with distinct directions inductively.
    # Starting level zero, all nonconstant directions have cost one.
    R=Y=1;rows=[];r=y=1
    for l in range(1,11):
        R,Y=2*R,2*R+Y
        r,y=(2,4) if l==1 else (18*r*r,72*y*r*r)
        assert (R,Y)==(2**l,2**(l+1)-1)
        rows.append(dict(level=l,physical=4**l,coherent_distance=R,orientation_privacy_through=Y-1,orientation_distinguishing_support=Y,minimum_perfect_read_support=3**l,minimum_direct_projected_parity_support=2*Y,
                         minimum_exact_code_preserving_parity_support=2*3**l,
                         minimum_real_line_subset_count=str(r),minimum_orientation_leak_subset_count=str(y),
                         minimum_perfect_read_subset_count_power_of_four=(3**l-1)//2))
    return rows
def main():
    threshold,derivative,levels=exact_access_levels()
    return dict(base_compressions=256,span_certificate=test_rule(),depth_distances=cost(),leaf_erasure_threshold=threshold,orientation_critical_contraction=derivative,independent_erasures=levels,level2_exact=level2())
if __name__=='__main__':print(json.dumps(main(),indent=2))
