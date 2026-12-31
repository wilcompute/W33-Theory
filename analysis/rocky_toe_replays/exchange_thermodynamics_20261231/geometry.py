import numpy as np,itertools,json
from scipy.linalg import eigh
from scipy.sparse import csr_matrix,eye,kron
from scipy.sparse.linalg import eigsh
def ck(x,t=1e-9):assert np.max(np.abs(x))<t,np.max(np.abs(x))
def err(x):return float(np.max(np.abs(x)))
I2=np.eye(2);sz=np.diag([.5,-.5]);sp=np.array([[0,1],[0,0]]);sm=sp.T
s1=[np.kron(a,I2) for a in [ (sp+sm)/2,(sp-sm)/(2j),sz]]
s2=[np.kron(I2,a) for a in [(sp+sm)/2,(sp-sm)/(2j),sz]]
T=[a+b for a,b in zip(s1,s2)];Tp=np.kron(sp,I2)+np.kron(I2,sp);Tm=Tp.T
Dplus=np.kron(sp,I2)-np.kron(I2,sp)
P=sum(a@b for a,b in zip(s1,s2))+.75*np.eye(4)
S=np.column_stack([np.array([0,1,-1,0])/np.sqrt(2),[1,0,0,0],np.array([0,1,1,0])/np.sqrt(2),[0,0,0,1]])
ck(S.T@P@S-np.diag([0,1,1,1]))
N=P-T[2];ck(S.T@N@S-np.diag([0,0,1,2]))
# exact selective creation from singlet to polarized triplet via at most two-spin local operator
Aplus=(Dplus+T[2]@Dplus+Dplus@T[2])/(-2*np.sqrt(2))
tar=np.zeros((4,4));tar[1,0]=1;ck(S.T@Aplus@S-tar)
ck(N@Aplus-Aplus@N);ck(P@Aplus-Aplus@P-Aplus)
# build full physical dimers+reservoir small system; actual operators, exact conservation
def embed(A,i,dims):
    X=csr_matrix([[1.]])
    for j,d in enumerate(dims):X=kron(X,csr_matrix(A) if i==j else eye(d),format='csr')
    return X
phys=[]
for M in [2,3,4]:
    dims=[4]*M+[M+1];ID=eye(int(np.prod(dims)),format='csr')
    ps=[embed(P,i,dims) for i in range(M)];ns=[embed(N,i,dims) for i in range(M)]
    tt=[embed(Tp,i,dims) for i in range(M)]
    a=np.diag(np.sqrt(np.arange(1,M+1)),1);aa=embed(a,M,dims);nr=embed(np.diag(np.arange(M+1)),M,dims)
    Hxy=sum((tt[i]@tt[j].T+tt[i].T@tt[j])/2 for i,j in itertools.combinations(range(M),2))
    pc=sum(ps);nmag=sum(ns);budget=pc+nr
    birth=sum((embed(Aplus,i,dims)@aa+embed(Aplus.T,i,dims)@aa.T) for i in range(M))
    c=.21;gamma=.03
    H=c*pc+Hxy+gamma*birth
    ck((H@nmag-nmag@H).toarray())
    ck((H@budget-budget@H).toarray())
    # physical sector is fixed Nmag=1 and budget M, no arbitrary number projection
    # use product basis of actual dimers (s,t+,t0,t-), reservoir number
    q=[]
    for mask in range(1,1<<M):
      m=mask.bit_count()
      for h in range(M):
        if (mask>>h)&1:
          v=np.array([1.])
          for j in range(M):v=np.kron(v,S[:,2 if j==h else 1 if (mask>>j)&1 else 0])
          v=np.kron(v,np.eye(M+1)[:,M-m]);q.append((mask,h,v))
    W=np.column_stack([x[2] for x in q]);ck(W.T@W-np.eye(len(q)))
    actual=W.T@(H@W);ck(H@W-W@actual)
    expected=np.zeros_like(actual)
    ix={(mask,h):i for i,(mask,h,_) in enumerate(q)}
    for i,(mask,h,_) in enumerate(q):
      m=mask.bit_count();expected[i,i]=c*m
      for j in range(M):
       if j!=h and (mask>>j)&1:expected[ix[mask,j],i]=1
       if j!=h:
        b=mask^(1<<j);expected[ix[b,h],i]=gamma*np.sqrt(M-m+(1 if (mask>>j)&1 else 0))
    ck(actual-expected)
    # xy hopping vs full isotropic extra diagonal count formula per readiness sector
    z=[embed(T[2],i,dims) for i in range(M)]
    Hzz=sum(z[i]@z[j] for i,j in itertools.combinations(range(M),2))
    zz=W.T@(Hzz@W)
    ck(zz-np.diag([(mask.bit_count()-1)*(mask.bit_count()-2)/2 for mask,h,_ in q]))
    phys.append(dict(M=M,physical_dimension=int(np.prod(dims)),exact_sector_dimension=len(q),native_matrix_residual=err(actual-expected),creation_residual=err(H@W-W@actual),conserved_budget_residual=err((H@budget-budget@H).toarray()),isotropic_extra_diagonal=sorted(set(np.diag(zz).tolist()))))
# effective moving attachment on all candidates. Marker is actual magnon. All candidate port data included,
# even inactive, so candidate birth changes only mask; graph hopping transfers data by dimer overlap 1/d.
def build(M,d,c,gamma,sign=1,isotropic=False):
    st=[]
    for mask in range(1,1<<M):
      for h in range(M):
        if (mask>>h)&1:
          for x in itertools.product(range(d),repeat=M-1):
            a=list(x);a.insert(h,d);st.append((mask,tuple(a)))
    idx={v:i for i,v in enumerate(st)};rows=[];cols=[];vals=[]
    counts=[]
    for i,(mask,a) in enumerate(st):
      m=mask.bit_count();h=a.index(d);counts.append(m)
      rows.append(i);cols.append(i);vals.append(c*m+(sign*(m-1)*(m-2)/2 if isotropic else 0))
      for j in range(M):
        if j!=h and (mask>>j)&1:
          b=list(a);b[h],b[j]=b[j],b[h];rows.append(idx[mask,tuple(b)]);cols.append(i);vals.append(sign/d)
        if j!=h:
          new=mask^(1<<j)
          rows.append(idx[new,a]);cols.append(i);vals.append(gamma*np.sqrt(M-m+(1 if (mask>>j)&1 else 0)))
    H=csr_matrix((vals,(rows,cols)),shape=(len(st),len(st)))
    assert np.max(abs((H-H.T).data))<1e-9 if (H-H.T).nnz else True
    return H,np.array(counts)
# E_m includes actual activation cost c m, kinetic gain from prior exact content theorem.
# At finite reservoir coupling readiness changes; test exact full finite model on both sides of coordination optimum.
results=[]
for M in [4,5,6]:
 for sign,iso,c in [(1,False,.15),(1,False,.3),(1,False,.4),(-1,False,.15),(1,True,.15)]:
    if M==6 and (iso or c!=.15 or sign<0):continue
    for gamma in [.001,.01,.04]:
      H,ms=build(M,3,c,gamma,sign,iso)
      e,v=eigsh(H,k=1,which='SA',tol=1e-9);p=abs(v[:,0])**2
      probs=[float(sum(p[ms==m])) for m in range(1,M+1)]
      bare=[c*m-((min(3,m-1) if sign>0 else m-1)/3)+(sign*(m-1)*(m-2)/2 if iso else 0) for m in range(1,M+1)]
      results.append(dict(M=M,dimension=H.shape[0],c=c,gamma=gamma,sign=sign,isotropic=iso,zero_birth_min=int(np.argmin(bare)+1),ground=float(e[0]),ready_distribution=probs,mean_ready=float(p@ms)))
# Native hopping sign can reverse through a high-energy mediator even when all exchange couplings positive.
# For one-magnon leaf interconnects, positive direct is +1. Two-link mediated path is negative.
med=[]
for delta in [5,10,30,100]:
    H=np.zeros((4,4));H[3,3]=delta;H[3,:3]=1;H[:3,3]=1
    e,v=eigh(H);P0=v[:3,:3];u,s,vv=np.linalg.svd(P0);rot=u@vv
    eff=rot@np.diag(e[:3])@rot.T
    med.append(dict(delta=delta,mediated_offdiag=float(eff[0,1]),times_delta=float(delta*eff[0,1]),analytic_leading=-1/delta))
# relay chain length 3, positive virtual sign from two denominators
for delta in [5,10,30,100]:
    H=np.diag([0.,0.,delta,delta]);H[0,2]=H[2,0]=H[2,3]=H[3,2]=H[3,1]=H[1,3]=1
    e,v=eigh(H);u,s,vv=np.linalg.svd(v[:2,:2]);rot=u@vv
    eff=rot@np.diag(e[:2])@rot.T
    med.append(dict(delta=delta,path_length=3,mediated_offdiag=float(eff[0,1]),times_delta2=float(delta**2*eff[0,1]),analytic_leading=1/delta**2))
# Microscopic diagonal cancellation by high-energy polarizable mediator per candidate edge.
# H_med(s)=Δ |1><1| + b s X, s=T_i^z+T_j^z; exact ground response f(s).
from scipy.optimize import brentq
cancel=[]
X=np.array([[0.,1.],[1.,0.]])
for Delta in [5,10,30,100]:
    f=lambda b,s:(Delta-np.sqrt(Delta**2+4*b*b*s*s))/2
    b=brentq(lambda b:1+f(b,2)-2*f(b,1),1e-12,1e4)
    xx=(3*Delta**2+(Delta-2)**2)/(4*(Delta-2));ck(b-np.sqrt((xx**2-Delta**2)/4))
    f1=f(b,1);grounds=[]
    for s0 in [0,1,2]:
        E,U=eigh(np.diag([0,Delta])+b*s0*X);grounds.append(U[:,0])
    r10=abs(np.vdot(grounds[0],grounds[1]));r21=abs(np.vdot(grounds[1],grounds[2]))
    rec=dict(Delta=Delta,coupling=b,large_candidate_upper_bounds={str(M):float(max(r10,r21)**(2*(M-2))) for M in [4,10,50,100,500]},counterterm_per_incidence=-f1,diagonal_binary_residual=float(abs(1+f(b,2)-2*f1)),overlap_10=float(r10),overlap_21=float(r21),cases=[])
    for M in [3,4]:
      edges=list(itertools.combinations(range(M),2));D=2**len(edges)
      edgeX=[embed(X,k,[2]*len(edges)) for k in range(len(edges))]
      edgeN=[embed(np.diag([0,Delta]),k,[2]*len(edges)) for k in range(len(edges))]
      # test all nontrivial ready counts: one magnon at h, matter recoupling normalized t/d.
      for m in range(2,M+1):
        H=np.zeros((m*D,m*D));P=np.zeros((m*D,m))
        for h in range(m):
            z=np.array([1 if j<m and j!=h else 0 for j in range(M)])
            diag=sum(z[i]*z[j] for i,j in edges)-f1*(M-1)*sum(z)
            Hh=diag*eye(D,format='csr')+sum(edgeN)+sum(b*(z[i]+z[j])*edgeX[e] for e,(i,j) in enumerate(edges))
            H[h*D:(h+1)*D,h*D:(h+1)*D]=Hh.toarray()
            v=np.array([1.])
            for i,j in edges:v=np.kron(v,grounds[z[i]+z[j]])
            P[h*D:(h+1)*D,h]=v
        # bare positive hopping (the spin selector only); demonstrate exact mediator dressed sector
        for i,j in itertools.combinations(range(m),2):
            H[i*D:(i+1)*D,j*D:(j+1)*D]=np.eye(D)
            H[j*D:(j+1)*D,i*D:(i+1)*D]=np.eye(D)
        hp=P.T@H@P
        pred=r21**(2*(m-2))*r10**(2*(M-m))
        ck(np.diag(hp));ck(abs(hp[0,1])-pred)
        e,U=eigh(H,subset_by_index=(0,m));Y=U[:,:m]
        ov=np.linalg.svd(P.T@Y,compute_uv=False)
        rec['cases'].append(dict(M=M,m=m,predicted_dressed_hop=float(pred),actual_projected_hop=float(hp[0,1]),exact_low_energy_gap=float(e[m]-e[m-1]),min_dressed_overlap=float(min(ov)**2),actual_ground=float(e[0])))
    cancel.append(rec)
print(json.dumps(dict(diagonal_cancellation=cancel,physical_dimer_sector=phys,coordination_reservoir_results=results,mediated_sign=med),indent=2))
