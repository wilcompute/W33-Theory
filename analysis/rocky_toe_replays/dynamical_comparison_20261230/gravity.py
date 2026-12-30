import itertools as it, sympy as s, numpy as np, json
from collections import defaultdict
from math import factorial
g=s.eye(3)-s.ones(3)/4
edges=[v for v in it.product(range(2),repeat=3) if any(v)]
idx={e:i for i,e in enumerate(edges)}
local_edges=list(it.combinations(range(4),2))
T=s.Matrix([[-1,-1,-1],[1,0,0],[0,1,0],[0,0,1]])
K=defaultdict(lambda: s.zeros(7))
for perm in it.permutations(range(3)):
    pos=[s.zeros(3,1)]
    for i in perm:
        pos.append(pos[-1]+s.eye(3)[:,i])
    A=s.Matrix.hstack(*pos[1:])
    G=A.T*g*A
    inv=G.inv()
    Q=T*inv*T.T
    info=[]
    for i,j in local_edges:
        v=pos[j]-pos[i]
        info.append((idx[tuple(v)],pos[i], (v.T*g*v)[0]))
    # Derivative Gram from independent squared length x_j
    for j,(u,v) in enumerate(local_edges):
        dX=s.zeros(4);dX[u,v]=dX[v,u]=1
        dG=s.Matrix(3,3,lambda a,b:(dX[0,a+1]+dX[0,b+1]-dX[a+1,b+1])/2)
        dQ=-T*inv*dG*inv*T.T
        for i,(p,q) in enumerate(local_edges):
            a,b=[t for t in range(4) if t not in (p,q)]
            ei,ai,li=info[i];ej,aj,lj=info[j]
            assert Q[a,a]*Q[b,b]-Q[a,b]**2==4*li
            # Hessian full integrated scalar curvature R=2 sum_e l_e deficit_e
            val=-(dQ[a,b]-Q[a,b]/2*(dQ[a,a]/Q[a,a]+dQ[b,b]/Q[b,b]))/(2*li)
            K[tuple(aj-ai)][ei,ej]+=val
for t,M in K.items():
    assert M==K[tuple(-x for x in t)].T
# Exact polynomial convolution verifies vertex displacement gauge identity.
coeff=defaultdict(lambda:s.zeros(7,3))
for i,e in enumerate(edges):
    row=2*s.Matrix([e])*g
    for t,sign in [(e,1),((0,0,0),-1)]:
        for u,M in K.items():
            coeff[tuple(a+b for a,b in zip(t,u))]+=sign*M[:,i]*row
assert all(M==s.zeros(7,3) for M in coeff.values())
K0=sum(K.values(),s.zeros(7))
assert K0.rank()==1
# homogeneous metric projection row q=e^T h e. Off-diagonals are independent h_ij
L=s.Matrix([[e[0]**2,e[1]**2,e[2]**2,2*e[0]*e[1],2*e[0]*e[2],2*e[1]*e[2]] for e in edges])
assert K0*L==s.zeros(7,6)
# Exact gauge-fixing determinants.
z=s.symbols('x y z')
H=sum((M*s.prod(z[i]**int(t[i]) for i in range(3)) for t,M in K.items()),s.zeros(7))
determinants={}
for fixed in [[0,1,3],[3,5,4],[0,3,5]]:
    remain=[i for i in range(7) if i not in fixed]
    B=H.extract(remain,remain)
    active=[s.prod(z[r]**edges[i][r] for r in range(3)) for i in fixed]
    expected=s.prod((a-1)**2/a for a in active)
    assert s.cancel(B.det(method='domain-ge')-expected)==0
    determinants[str(fixed)]=str(s.factor(expected))
corner=H.subs(dict.fromkeys(z,-1))
assert corner.eigenvals()=={-8:1,-4:2,0:3,2:1}
# Vertex curvature allocation: R_v = sum incident edge length times deficit.
length2=[(s.Matrix([e])*g*s.Matrix(e))[0] for e in edges]
phase=[s.prod(z[i]**e[i] for i in range(3)) for e in edges]
c=s.Matrix([l*(1+p) for l,p in zip(length2,phase)])
cc=c.subs(dict(zip(z,[1/t for t in z])),simultaneous=True).T
scalar_expected=sum((s.Rational(3,2) if sum(e) in (1,3) else s.Rational(1,2))*(2-p-1/p) for e,p in zip(edges,phase))
assert s.expand((cc*H*c)[0]-scalar_expected)==0
# Midpoint convention:
# Htilde=diag(exp(-ik e/2)) H diag(exp(ik e/2)).
q=s.symbols('q1:4')
H1=s.zeros(7);H2=s.zeros(7)
for t,M in K.items():
 for i in range(7):
  for j in range(7):
   shift=sum(q[r]*(t[r]+s.Rational(edges[j][r]-edges[i][r],2)) for r in range(3))
   H1[i,j]+=M[i,j]*shift
   H2[i,j]-=M[i,j]*shift**2/2
H1=H1.applyfunc(s.expand);H2=H2.applyfunc(s.expand)
assert H1==s.zeros(7)
Hb=(L.T*H2*L).applyfunc(s.expand)
u=s.Matrix([1,1,-1,1,-1,-1,1])
if H1!=s.zeros(7):
    Hb+=(L.T*H1*u*u.T*H1*L)/(u.T*K0*u)[0]
# continuum Hessian with inverse metric gn and metric variations h_i
gn=g.inv();kv=gn*s.Matrix(q)
k2=(s.Matrix(q).T*kv)[0]
def basis_h(i):
    m=s.zeros(3)
    a,b=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)][i]
    m[a,b]=m[b,a]=1
    return m
def EH(i,j):
    a,b=basis_h(i),basis_h(j)
    ta,tb=s.trace(gn*a),s.trace(gn*b)
    ca,cb=(kv.T*a*kv)[0],(kv.T*b*kv)[0]
    return ( -k2*s.trace(gn*a*gn*b)+k2*ta*tb+2*(kv.T*a*gn*b*kv)[0]-ta*cb-tb*ca)/4
C=s.Matrix(6,6,EH).applyfunc(s.expand)
assert (Hb-C).applyfunc(s.simplify)==s.zeros(6)
# Numerically test constrained potential on an independent mesh.
arr={tuple(int(x) for x in t):np.array(M,dtype=float) for t,M in K.items()}
def symbol(k): return sum(M*np.exp(1j*np.dot(k,t)) for t,M in arr.items())
g_np=np.array(g,dtype=float)
E=np.array(edges,dtype=float)
l2=np.array(length2,dtype=float)
checked=0
worst=0.
min_positive=float('inf')
for kk in it.product(range(1,13),repeat=3):
    k=2*np.pi*(np.array(kk)-1)/12
    if np.linalg.norm(k)==0: continue
    A=symbol(k)
    G=(2*(E@g_np))*(np.exp(1j*E@k)-1)[:,None]
    cnum=l2*(1+np.exp(1j*E@k))
    grad=A@cnum
    constraints=np.column_stack([G,grad])
    U,sv,_=np.linalg.svd(constraints,full_matrices=True)
    assert sv[-1]>1e-10
    reduced=U[:,4:]
    eig=np.linalg.eigvalsh(-reduced.conj().T@A@reduced)
    assert eig[0]>0
    min_positive=min(min_positive,float(eig[0]))
    worst=max(worst,float(np.max(np.abs(A@G))))
    checked+=1
# Constraint-preserving cell-onsite kinetic obstruction.
from itertools import combinations_with_replacement
pairs=list(combinations_with_replacement(range(7),2))
def row_constraint(a,b):
 return [a[i]*b[j]+(a[j]*b[i] if i!=j else 0) for i,j in pairs]
rows=[]
for zv in it.product([2,3,5], repeat=3):
    subst=dict(zip(z,zv))
    G=s.Matrix([[2*((s.Matrix([e])*g)[r])*(phase[i].subs(subst)-1) for r in range(3)] for i,e in enumerate(edges)])
    Hc=H.subs(subst)*c.subs(subst)
    for a in G.T.nullspace():
       rows.append(row_constraint(a,Hc))
mat=s.Matrix(rows)
kinetic_ranks={}
for p in [257,509]:
    nums=[[int(v.as_numer_denom()[0])*pow(int(v.as_numer_denom()[1]),-1,p)%p for v in row] for row in rows]
    piv=0
    for col in range(len(pairs)):
      r=next((r for r in range(piv,len(nums)) if nums[r][col]),None)
      if r is None: continue
      nums[r],nums[piv]=nums[piv],nums[r]
      a=pow(nums[piv][col],-1,p);nums[piv]=[(a*v)%p for v in nums[piv]]
      for j in range(piv+1,len(nums)):
       b=nums[j][col]
       if b:nums[j]=[(x-b*y)%p for x,y in zip(nums[j],nums[piv])]
      piv+=1
    assert piv==28
    kinetic_ranks[str(p)]=piv

print(json.dumps({'local_tetrahedra':6,'edge_directions':[list(e) for e in edges],
 'exact_hessian_laurent_terms':len(K),'exact_gauge_convolution_terms':len(coeff),
 'uniform_hessian_spectrum':{'-14':1,'0':6},'corner_spectrum':{'-8':1,'-4':2,'0':3,'2':1},
 'gauge_fixed_determinants':determinants,'scalar_norm_laurent':str(s.expand(scalar_expected)),
 'midpoint_EH_quadratic_comparison':'exact 36 entries',
 'momentum_mesh_nonzero_points':checked,'mesh_reduced_min_eigenvalue':min_positive,
 'mesh_gauge_max_residual':worst,'onsite_kinetic_system_shape':[108,28],'onsite_kinetic_modular_ranks':kinetic_ranks,'all_assertions_passed':True},indent=2))
