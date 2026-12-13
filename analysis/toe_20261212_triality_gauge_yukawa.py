"""Spin8 vector-spinor Yukawa compiler and coupled one-loop fixed-point search."""
import numpy as np,itertools as it,json
from fractions import Fraction as F
from pathlib import Path
import sympy as sp
from scipy.optimize import root
# Real triality Clifford matrices from octonion left multiplication.
triples=[(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]
G=np.zeros((8,8,8),dtype=np.int64);G[0]=np.eye(8,dtype=int)
for i in range(1,8): G[i,i,0]=1;G[i,0,i]=-1
for a,b,c in triples:
 for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:G[i,k,j]=1;G[j,k,i]=-1
for i,j in it.product(range(8),repeat=2):assert np.array_equal(G[i]@G[j].T+G[j]@G[i].T,2*(i==j)*G[0])
Cs=np.hstack([g.T for g in G]);Cc=np.hstack(G)
Ps=8*np.eye(64,dtype=int)-Cs.T@Cs;Pc=8*np.eye(64,dtype=int)-Cc.T@Cc
assert np.array_equal(Ps@Ps,8*Ps) and np.array_equal(Pc@Pc,8*Pc) and np.trace(Ps)==np.trace(Pc)==448
V=[Ps@np.kron(np.eye(8,dtype=int),g)@Pc for g in G]
def trpart(T):
 t=np.einsum('iik->k',T);return (np.einsum('ij,k->ijk',np.eye(8),t)+np.einsum('ik,j->ijk',np.eye(8),t)+np.einsum('jk,i->ijk',np.eye(8),t))/10
def mat(T):return Ps@np.einsum('ijk,kab->iajb',T,G).reshape(64,64)@Pc
H=[];weights=[]
for p in it.combinations_with_replacement(range(8),3):
 T=np.zeros((8,8,8),dtype=int);perm=set(it.permutations(p))
 for x in perm:T[x]=1
 trace=np.einsum('iik->k',T);U=10*T.copy()
 for i,j in it.product(range(8),repeat=2):U[i,i,j]-=trace[j];U[i,j,i]-=trace[j];U[j,i,i]-=trace[j]
 assert not np.any(np.einsum('iik->k',U))
 H.append(mat(U));weights.append(F(1,100*len(perm)))
sets=[(V,[F(1)]*8),(H,weights)]
# Check representation covariance of the projector and vector Clifford map.
for a,b in it.combinations(range(8),2):
 D=np.zeros((8,8),int);D[a,b]=2;D[b,a]=-2
 S=G[a]@G[b].T;C=G[a].T@G[b]
 Ds=np.kron(D,np.eye(8,dtype=int))+np.kron(np.eye(8,dtype=int),S)
 Dc=np.kron(D,np.eye(8,dtype=int))+np.kron(np.eye(8,dtype=int),C)
 assert not np.any(Ds@Ps-Ps@Ds) and not np.any(Dc@Pc-Pc@Dc)
 for k in range(8):assert np.array_equal(Ds@V[k]-V[k]@Dc,sum(D[l,k]*V[l] for l in range(8)))
# Exact contraction closure, using integer weights with denominator 600.
Acoef=[];details=[]
for i,rep in enumerate([V[0],H[0]]):
 row=[]
 for j,(mats,w) in enumerate(sets):
  nums=[int(v*600) for v in w];assert all(F(n,600)==v for n,v in zip(nums,w))
  ss=sum(n*(B@B.T) for B,n in zip(mats,nums))
  cc=sum(n*(B.T@B) for B,n in zip(mats,nums))
  cas=F(int(np.trace(ss)),600*4096*56)
  assert np.array_equal(ss*cas.denominator*8,Ps*(cas.numerator*600*4096))
  assert np.array_equal(cc*cas.denominator*8,Pc*(cas.numerator*600*4096))
  cross=sum(2*n*(B@rep.T@B) for B,n in zip(mats,nums))
  tr=sum(2*n*int(np.sum(rep*B))*B for B,n in zip(mats,nums))
  norm=int(np.sum(rep*rep))
  x=F(int(np.sum(rep*cross)),norm*600*4096);t=F(int(np.sum(rep*tr)),norm*600*4096)
  assert np.array_equal(cross*x.denominator,rep*(x.numerator*600*4096))
  assert np.array_equal(tr*t.denominator,rep*(t.numerator*600*4096))
  row.append(cas+x+t);details.append([i,j,str(cas),str(x),str(t)])
 Acoef.append(row)
assert Acoef==[[F(407,4),F(-48,5)],[F(-9,2),F(152,5)]]
A=sp.Matrix(Acoef);a=sp.Rational(3,43);u,v=A.inv()*sp.ones(2,1)*(sp.Rational(1,2)+45*a)
eig=np.linalg.eigvals(2*np.diag([float(u),float(v)])@np.array(A,float))
assert u>0 and v>0 and min(eig)>0
out=dict(fermion_dimensions=[56,56],fermion_indices=[15,15],gauge_b0='-43/6',
 fixed_point_rescaled_squared=[str(a),str(u),str(v)],Yukawa_matrix=[[str(c) for c in row] for row in Acoef],contractions=details,
 stability_gauge_yukawa=[1.0,*map(float,eig)],scope='one loop, 4-epsilon, two real Yukawas, not complete scalar stability')
print('GAUGE YUKAWA',out,flush=True)
# Full quartic flow in previous eight-invariant basis: numerical reconstruction
# of one-loop effective-potential terms in Landau gauge, followed by root search.
data=Path(__file__).resolve().parents[1]/'data'
j=json.loads((data/'toe_20261212_eight_invariant_rg_algebra.json').read_text(encoding='utf-8-sig'))
beta=np.array([[float(F(x)) for x in r] for r in j['beta_structure_constants']]).reshape(8,8,8)
edges=list(it.combinations(range(4),2))
def eins(g):
 slots=[list(range(3)) for _ in range(4)];labels=[['']*3 for _ in range(4)];k=0
 for (i,l),n in zip(edges,g):
  for _ in range(n):labels[i][slots[i].pop()]=labels[l][slots[l].pop()]=chr(97+k);k+=1
 for i in range(4):
  if slots[i]:
   assert len(slots[i])==2
   for q in slots[i]:labels[i][q]=chr(97+k)
   k+=1
 return ','.join(''.join(l) for l in labels)+'->'
subs=[eins(g) for g in j['basis']]
def val(T):return np.array([np.einsum(e,T,T,T,T,optimize=True) for e in subs])
af,uf,vf=map(float,(a,u,v))
gamma8=105*uf-10.5*af;gamma112=16*vf-40.5*af
gens=[]
for i,k in it.combinations(range(8),2):
 D=np.zeros((8,8));D[i,k]=1/np.sqrt(2);D[k,i]=-1/np.sqrt(2);gens.append(D)
def norm_inner(T,U):return (6*np.sum(T*U)+9*np.dot(np.einsum('iik->k',T),np.einsum('iik->k',U)))/960
def source(T):
 L=trpart(T);H0=T-L;dv=np.einsum('iik->k',T)*3/10
 M=(np.sqrt(uf/8)*sum(z*B for z,B in zip(dv,V))+np.sqrt(vf/160)*mat(H0))/64
 X=M.T@M
 fg=-48*np.sum(X*X)
 R=[np.einsum('ia,ajk->ijk',D,T)+np.einsum('ja,iak->ijk',D,T)+np.einsum('ka,ija->ijk',D,T) for D in gens]
 W=np.array([[norm_inner(A,B) for B in R] for A in R])
 return 36*af**2*np.sum(W*W)+fg
rng=np.random.default_rng(183)
samples=[];der=[];sources=[]
for k in range(52):
 T=rng.normal(size=(8,8,8));T=sum(T.transpose(p) for p in it.permutations(range(3)))/6
 L=trpart(T);T=T-L+L*10**rng.uniform(-.7,.7);T/=np.sqrt(norm_inner(T,T))
 D=gamma8*trpart(T)+gamma112*(T-trpart(T))
 samples.append(val(T));sources.append(source(T))
 der.append([sum(np.einsum(e,*[D if i==h else T for i in range(4)],optimize=True) for h in range(4)) for e in subs])
Z=np.array(samples);Y=np.array(der);S=np.array(sources)
lin=np.linalg.lstsq(Z,Y,rcond=None)[0]-np.eye(8);src=np.linalg.lstsq(Z,S,rcond=None)[0]
err=max(np.linalg.norm(Z@lin-(Y-Z))/np.linalg.norm(Y-Z),np.linalg.norm(Z@src-S)/np.linalg.norm(S))
assert err<1e-8
# Scale coefficient basis by 1e-4 as in previous search.
C0=beta*1e-4;src0=src*1e4
fn=lambda x:lin@x+np.einsum('i,j,ijk->k',x,x,C0)+src0
jac=lambda x:lin+2*np.einsum('j,ijk->ki',x,C0)
found=[]
for k in range(600):
 seed=(found[k%len(found)] if found and k%3==0 else np.zeros(8))+rng.normal(size=8)*10**rng.uniform(-1,1.6)
 s=root(fn,seed,jac=jac,tol=1e-10)
 if np.linalg.norm(fn(s.x))>1e-7 or any(np.linalg.norm(s.x-f)<1e-5 for f in found):continue
 found.append(s.x)
out['quartic_search']=dict(reconstruction_relative_residual=float(err),linear=lin.tolist(),source=src.tolist(),
 roots=[dict(coefficients=(x*1e-4).tolist(),residual=float(np.linalg.norm(fn(x))),eigenvalues=[[float(y.real),float(y.imag)] for y in np.linalg.eigvals(jac(x))],
 sample_potential_min=float(min(Z@x*1e-4))) for x in found],complete=False,
 convention='lambda(phi^4)/24 potential, Weyl trace -24 Tr M^4, gauge +36 Tr M_g^4, gamma=Tr Y^dagger Y-3g²C2')
print('QUARTIC CANDIDATES',len(found),[(min(np.linalg.eigvals(jac(x)).real),min(Z@x*1e-4)) for x in found],flush=True)
(data/'toe_20261212_triality_gauge_yukawa.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
