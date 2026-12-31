import numpy as np,itertools,json,math
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
def ck(x,t=1e-9):assert np.max(abs(x))<t,np.max(abs(x))
def err(x):return float(np.max(abs(x)))
def vectors(dirs,p=.25):
    dirs=np.array(dirs).reshape(-1,3)
    return np.column_stack([np.full(len(dirs),np.sqrt(p)),np.sqrt(1-p)*dirs])
def binding(x,t=1,D=1):return (np.sqrt(D*D+4*t*t*np.array(x))-D)/2
def binding_beta(x,beta,t=1,D=1):
    # numerically stable log cosh
    r=np.sqrt(D*D/4+t*t*np.array(x))
    lc=lambda z:np.logaddexp(z,-z)-np.log(2)
    return 2/beta*(lc(beta*r/2)-lc(beta*D/4))
def spec(dirs,p=.25):
    V=vectors(dirs,p);return np.maximum(0,np.linalg.eigvalsh(V.T@V))
def energy(dirs,c=.52,p=.25,holes=0):
    # m ligand electrons initially; fill m−holes lowest physical modes
    V=vectors(dirs,p);m=len(V)
    H=np.block([[np.eye(4),V.T],[V,np.zeros((m,m))]])
    E=np.linalg.eigvalsh(H)
    return float(c*m+sum(E[:m-holes])),E
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
square=np.array([[1,0,0],[0,1,0],[-1,0,0],[0,-1,0]])
ck(vectors(tet)@vectors(tet).T-np.eye(4))
et,_=energy(tet);es,_=energy(square);assert et<es
ht,_=energy(tet,holes=1);hs,_=energy(square,holes=1);assert hs<ht
# p not necessarily 1/4: tetra saturates exact pinching/majorization bound for m=4.
rng=np.random.default_rng(82);tests=[]
for p in [.05,.1,.25,.4,.6,.9]:
    bound=-sum(binding([4*p]+[4*(1-p)/3]*3))+4*.52
    ck(energy(tet,p=p)[0]-bound)
    dif=[]
    for _ in range(150):
      n=rng.normal(size=(4,3));n/=np.linalg.norm(n,axis=1)[:,None]
      dif.append(energy(n,p=p)[0]-bound)
    assert min(dif)>-1e-10
    tests.append(dict(p=p,tetra_energy=bound,min_random_excess=float(min(dif))))
# all m shell selection from concavity, overcapacity tangent bound
c=.52;f1=float(binding(1));slope=1/np.sqrt(5);assert slope<c<f1
bounds=[]
for m in range(21):
    lb=m*(c-f1) if m<=4 else m*c-4*float(binding(m/4))
    bounds.append([m,lb])
assert min(bounds,key=lambda x:x[1])[0]==4
# finite-temperature grand canonical bond free energy increment; same concavity, changing window.
thermal=[]
for beta in [.5,1,2,5,10,20,50,100,200]:
    f=float(binding_beta(1,beta))
    der=np.tanh(beta*np.sqrt(5)/4)/np.sqrt(5)
    assert f>=der-1e-12
    # numerical concavity as independent check
    xx=np.linspace(.001,10,100);v=binding_beta(xx,beta)
    assert max(np.diff(v,2))<=1e-10
    lb=[m*(c-f) if m<=4 else m*c-4*float(binding_beta(m/4,beta)) for m in range(21)]
    thermal.append(dict(beta=beta,window=[float(der),f],envelope_min=int(np.argmin(lb))))
# finite physical direction catalogue (cube corner and axial lobes)
cube=np.array(list(itertools.product([-1,1],repeat=3)))/np.sqrt(3)
pool=np.vstack([cube,np.eye(3),-np.eye(3)])
subs=[]
for mask in range(1<<len(pool)):
    ids=[i for i in range(len(pool)) if mask>>i&1];m=len(ids)
    spc=spec(pool[ids]);sto=abs(m-4)<1e-12 and err(spc-np.ones(4))<1e-8
    subs.append((m,spc,sto))
E0=np.array([c*m-sum(binding(spc)) for m,spc,_ in subs])
minidx=np.flatnonzero(abs(E0-E0.min())<1e-9)
assert len(minidx)==2 and all(subs[i][2] for i in minidx)
annealed=[]
for beta in [5,10,20,50,100,200]:
    F=np.array([c*m-sum(binding_beta(z,beta)) for m,z,_ in subs])
    ww=np.exp(-beta*(F-min(F)));ww/=ww.sum()
    q=[float(sum(ww[i] for i,(mm,_,_) in enumerate(subs) if mm==m)) for m in range(len(pool)+1)]
    annealed.append(dict(beta=beta,m4_probability=q[4],exact_tetra_probability=float(sum(ww[i] for i,(_,_,s) in enumerate(subs) if s)),mean_m=float(np.dot(np.arange(len(q)),q))))
# exact physical CAR model: pool six candidates, each has ligand orbital and reservoir orbital;
# reservoir hole makes candidate active; hub-ligand hopping requires reservoir empty.
# Fixed total electron count M, at γ=0 each mask m contains m mobile electrons, all other reservoirs occupied.
pool=np.vstack([tet,np.eye(3)[:2]])
def bits(k,n):return [i for i in range(n) if k>>i&1]
def hop(x,i,j):
    if not (x>>j&1) or (x>>i&1):return None,0
    lo,hi=sorted([i,j]);par=(x & (((1<<hi)-1)^((1<<(lo+1))-1))).bit_count()
    return x^(1<<i)^(1<<j),(-1)**par
def build(dirs,gamma,hole=0):
    M=len(dirs);n=4+2*M;vec=vectors(dirs)
    st=[];masks=[]
    # fixed M-hole electrons, inactive ligand forbidden; one physical vacancy only if hole=1.
    for occ in itertools.combinations(range(n),M-hole):
      x=sum(1<<i for i in occ);mask=0;ok=True
      for i in range(M):
        if x>>(4+M+i)&1:
            if x>>(4+i)&1:ok=False;break
        else:mask|=1<<i
      if ok:st.append(x);masks.append(mask)
    ix={x:i for i,x in enumerate(st)};rows=[];cols=[];vals=[]
    for a,x in enumerate(st):
        m=masks[a].bit_count()
        rows.append(a);cols.append(a);vals.append(c*m+sum(x>>i&1 for i in range(4)))
        for j in range(M):
          if masks[a]>>j&1:
            for i in range(4):
              for x0,y0 in [(i,4+j),(4+j,i)]:
                z,s=hop(x,x0,y0)
                if s:rows.append(ix[z]);cols.append(a);vals.append(s*vec[j,i])
          for x0,y0 in [(4+j,4+M+j),(4+M+j,4+j)]:
            z,s=hop(x,x0,y0)
            if s:rows.append(ix[z]);cols.append(a);vals.append(gamma*s)
    H=csr_matrix((vals,(rows,cols)),shape=(len(st),len(st)))
    assert np.max(abs((H-H.T).data))<1e-9 if (H-H.T).nnz else True
    return H,np.array(masks),np.array(st,dtype=np.int64)
dyn=[]
for M in [5,6]:
 for hole in [0,1]:
  for g in [0,.01,.05,.1]:
    H,mask,st=build(pool[:M],g,hole)
    e,v=eigsh(H,k=1,which='SA',tol=1e-11);p=abs(v[:,0])**2
    dist=[float(sum(p[np.array([int(x).bit_count()==m for x in mask])])) for m in range(M+1)]
    hub=[float(sum(p[np.array([(int(x)&15).bit_count()==r for x in st])])) for r in range(5)]
    if g==0:
       expected=min(energy(pool[[j for j in range(M) if a>>j&1]],holes=hole)[0] for a in range(1<<M) if a.bit_count()>=hole)
       ck(e[0]-expected)
    dyn.append(dict(M=M,physical_modes=4+2*M,particles=M-hole,hole=hole,gamma=g,dimension=H.shape[0],ground=float(e[0]),ready_dist=dist,tetra_probability=float(sum(p[mask==15])),hub_occupation_distribution=hub))
# Fermionic sign shell orientation witness: amplitude to transfer a filled four-ligand shell into
# the central four *physical orbitals* is exterior determinant, not a site relabeling rule.
from scipy.linalg import expm
tau=np.pi/np.sqrt(5)
orientation=[]
for orient in [tet,tet@np.diag([-1,1,1]),tet@np.diag([-1,-1,1])]:
    V=vectors(orient)
    H=np.block([[np.eye(4),V.T],[V,np.zeros((4,4))]])
    U=expm(-1j*H*tau);ampl=np.linalg.det(U[:4,4:])
    # independently construct 70D four-fermion Hamiltonian with exact CAR signs
    fs=[sum(1<<i for i in occ) for occ in itertools.combinations(range(8),4)];ix={x:i for i,x in enumerate(fs)}
    F=np.zeros((70,70))
    for k,x in enumerate(fs):
      for i in range(8):
        F[k,k]+=H[i,i]*((x>>i)&1)
        for j in range(8):
          if i==j or abs(H[i,j])<1e-15:continue
          y,s=hop(x,i,j)
          if s:F[ix[y],k]+=s*H[i,j]
    ck(F-F.T);v=expm(-1j*F*tau)[ix[15],ix[240]];ck(v-ampl)
    orientation.append(dict(det_hybrid=float(np.linalg.det(V)),amplitude=[float(ampl.real),float(ampl.imag)],probability=float(abs(ampl)**2),fock_residual=float(abs(v-ampl))))
ck(np.array(orientation[0]['amplitude'])+np.array(orientation[1]['amplitude']))
ck(np.array(orientation[0]['amplitude'])-np.array(orientation[2]['amplitude']))
# local orientation stiffness at tetrahedron, 8 tangent directions and 3 rotation zero modes
tangent=[]
for q,n in enumerate(tet):
    v=np.cross(n,[1,0,0]);v/=np.linalg.norm(v);w=np.cross(n,v)
    for a in [v,w]:
       A=np.zeros((4,3));A[q]=a;tangent.append(A)
G=[]
for A in tangent:G.append((.75*(A@tet.T+tet@A.T)).ravel())
Jg=np.column_stack(G);Hess=2/5**1.5*Jg.T@Jg
hshape=np.linalg.eigvalsh(Hess);assert sum(hshape<1e-10)==3
test=[]
for h in [.02,.01,.005,.0025]:
    coeff=rng.normal(size=8);coeff/=np.linalg.norm(coeff)
    shift=sum(a*b for a,b in zip(coeff,tangent))
    nn=tet+h*shift;nn/=np.linalg.norm(nn,axis=1)[:,None]
    predicted=.5*h*h*coeff@Hess@coeff
    actual=energy(nn)[0]-et
    test.append(dict(h=h,actual=actual,predicted=float(predicted),ratio=float(actual/predicted)))
# angular force stiffness at tetrahedron: derivative of binding via exact Hessian of Gram; test small tangent distortions.
# central orbital local occupation bounded 4 for all states by CAR, independent of number ligands or T.
print(json.dumps(dict(fermion_orientation_transfer=orientation,shape_hessian_spectrum=hshape.tolist(),shape_quadratic_tests=test,tetra_energy=et,square_energy=es,tetra_hole_energy=ht,square_hole_energy=hs,random_geometry_tests=tests,zeroT_cost_window=[float(slope),f1],count_lower_bounds=bounds,thermal_cost_windows=thermal,finite_catalogue_annealed=annealed,fermionic_reservoir=dyn),indent=2))
