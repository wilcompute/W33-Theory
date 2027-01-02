"""Odd-degree bipartite cubic quantum-link geometry: exact contractible loop rows; Gaussian limit only."""
import numpy as np,itertools,json
from pathlib import Path
import sympy as sy
D=np.vstack([np.zeros(3,dtype=int),np.eye(3,dtype=int),-np.eye(3,dtype=int)])
# square oriented A-to-B edges each (origin, edge type, sign)
def canonical(edges):
    out=[]
    for s in (1,-1):
      for shift,_,_ in edges:
        out.append(tuple(sorted((tuple(np.array(x)-shift),i,s*a) for x,i,a in edges)))
    return min(out)
loops=set()
for i,j,k,l in itertools.product(range(7),repeat=4):
    a=D[i]-D[j]
    if i==j or j==k or k==l or l==i or np.any(a+D[k]-D[l]): continue
    loops.add(canonical([(tuple([0]*3),i,1),(tuple(a),j,-1),(tuple(a),k,1),(tuple([0]*3),l,-1)]))
loops=sorted(loops)
def F(q):
    mat=np.zeros((len(loops),7),complex)
    for r,edges in enumerate(loops):
      for x,i,a in edges: mat[r,i]+=a*np.exp(1j*np.dot(q,x))
    return mat
def G(q):return np.column_stack([np.full(7,-1),np.exp(1j*D@q)])
def spec(q):
    v=np.linalg.eigvalsh(F(q).conj().T@F(q))
    assert np.max(np.abs(F(q)@G(q)))<1e-10
    return v
# exact k=0 spectrum and optical Schur coefficient
f0=sy.Matrix(np.real(F(np.zeros(3))).astype(int))
M=f0.T*f0
print('loops',len(loops),'M',M,'spec',M.eigenvals())
# k going along integer directions: acoustic vectors = signed direction span, quotient high optical.
# F(k) = F0+i*t*F1+... ; nullspace optical relaxation projects out range(F0)
P=sy.eye(len(loops))-f0*f0.pinv()
DD=sy.Matrix(D)
for q in [(1,0,0),(1,1,0),(1,1,1),(2,3,5)]:
    f1=sy.zeros(len(loops),7)
    for r,edges in enumerate(loops):
      for x,i,a in edges: f1[r,i]+=a*sum(xx*qq for xx,qq in zip(x,q))
    K=DD.T*f1.T*P*f1*DD/2
    Q=sy.Matrix(q); print('optical',q,K,'expected',sy.eye(3)*Q.dot(Q)-Q*Q.T)
# count all-π signed-loop constraints using 2^3 periodic sample (parallel bonds distinct)
def bits_rref(rows):
    basis={}
    for row in rows:
      while row:
        p=row.bit_length()-1
        if p in basis:row ^=basis[p]
        else:basis[p]=row;break
    return len(basis)
L=3
coords=list(itertools.product(range(L),repeat=3)); m={x:i for i,x in enumerate(coords)}
rows=[]
for x,edges in itertools.product(coords,loops):
  z=0
  for y,i,a in edges: z^=1<<(7*m[tuple((np.array(x)+y)%L)]+i)
  rows.append(z)
print('pi constraints',bits_rref(rows),bits_rref([2*r+1 for r in rows]))
dirs=[(1,0,0),(1,1,0),(1,1,1),(2,3,5)]
results=[]
for q in dirs:
  for t in [.3,.1,.03,.01]:
    d=np.array(q,float);d/=np.linalg.norm(d)
    v=spec(t*d)
    results.append(dict(direction=q,t=t,acoustic_over_t2=(v[2:4]/t**2).tolist(),optical=v[4:].tolist()))
print(results)
out=dict(loops=len(loops),zero_spectrum={str(k):v for k,v in M.eigenvals().items()},pi_rank=bits_rref(rows),pi_aug_rank=bits_rref([2*r+1 for r in rows]),results=results)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
# Laurent polynomial certificate over Z: C(C-alpha)(C-(14-alpha))=0.
# Multiplicities fixed by tr C=42-alpha and tr C²=2alpha²+3(14-alpha)².
from collections import Counter
def add(*ps):
    c=Counter()
    for p in ps:c.update(p)
    return {k:v for k,v in c.items() if v}
def scale(p,s):return {k:s*v for k,v in p.items() if s*v}
def mul(p,q):
    c=Counter()
    for x,a in p.items():
      for y,b in q.items():c[tuple(i+j for i,j in zip(x,y))]+=a*b
    return {k:v for k,v in c.items() if v}
def adj(p):return {tuple(-i for i in k):v for k,v in p.items()}
def mm(A,B):return [[add(*(mul(x,y) for x,y in zip(row,col))) for col in zip(*B)]for row in A]
def ma(A,B):return [[add(x,y)for x,y in zip(a,b)]for a,b in zip(A,B)]
def ms(A,p):return [[mul(x,p)for x in r]for r in A]
origin=(0,0,0)
I=lambda n:[[({origin:1}if i==j else {})for j in range(n)]for i in range(n)]
Fsym=[[{}for _ in range(7)]for _ in loops]
for r,edges in enumerate(loops):
 for x,i,a in edges:Fsym[r][i]=add(Fsym[r][i],{x:a})
Cs=mm([[adj(x)for x in col]for col in zip(*Fsym)],Fsym)
a={origin:6,**{tuple(d):-1 for d in D[1:]}}
b=add({origin:14},scale(a,-1))
cert=mm(mm(Cs,ma(Cs,ms(I(7),scale(a,-1)))),ma(Cs,ms(I(7),scale(b,-1))))
assert not any(p for r in cert for p in r)
tr=lambda A:add(*(A[i][i]for i in range(len(A))))
assert tr(Cs)==add(scale(a,2),scale(b,3))
assert tr(mm(Cs,Cs))==add(scale(mul(a,a),2),scale(mul(b,b),3))
out["exact_laurent_certificate"]=True
# explicit staggered pi hopping checks
def sg(x,i):
    if i==0:return 1
    axis=(i-1)%3
    if i<=3:return (-1)**(sum(x[:axis])%2)
    return -(-1)**(sum((np.array(x)-D[1+axis])[:axis])%2)
for x in itertools.product((0,1),repeat=3):
 for edges in loops:
    assert np.prod([sg(np.array(x)+y,i)for y,i,_ in edges])==-1
# even size, physical hop matrix at T0=1.3,T=0.73. D_i anticommute, square = centred axial Laplacian.
checks=[]
for L in (2,4,6):
 coords=list(itertools.product(range(L),repeat=3));idx={x:i for i,x in enumerate(coords)}
 from scipy.sparse import csr_matrix,eye
 Ps=[]
 for ax in range(3):
  A=np.zeros((L**3,L**3))
  for x in coords:
   for i in (ax+1,ax+4):
    y=tuple((np.array(x)+D[i])%L);A[idx[x],idx[y]]+=sg(x,i)
  A=csr_matrix(A);assert not (A+A.T).nnz;Ps.append(A)
 for i in range(3):
  for j in range(i):assert not (Ps[i]@Ps[j]+Ps[j]@Ps[i]).nnz
 Ti=1.3*eye(L**3)+.73*sum(Ps)
 M2=Ti.T@Ti
 exc=1.3**2*eye(L**3)-.73**2*sum(p@p for p in Ps)
 assert np.max(np.abs((M2-exc).toarray()))<1e-12
 ev=np.linalg.eigvalsh(M2.toarray())
 expected=sorted(1.3**2+4*.73**2*sum(np.sin(2*np.pi*np.array(k)/L)**2)for k in coords)
 checks.append(dict(L=L,spectrum_error=float(np.max(np.abs(ev-expected)))))
out["matter_pi_flux"]=dict(all_faces_pi=True,checks=checks,t0=1.3,t=.73)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact Laurent and matter pi checks',checks)
