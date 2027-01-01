"""Exact Dwork continuous-line and invariant deformation test over certified prime reductions."""
import itertools as it
from collections import Counter
from pathlib import Path
import json, math
import numpy as np
import sympy as s
P=Path(__file__).resolve().parent
x=s.symbols('x0:5');a,b,c,d=x[1:]
src=[s.sympify(z) for z in json.loads((P/'source_aligned.json').read_text(encoding='utf-8'))['cubics']]
AA={(1,2):-3*a*b-3*d*d,(1,3):-c*d,(1,4):-2*b*d+3*c*c,(2,3):3*b*d-c*c,(2,4):-a*d+2*b*c,(3,4):-2*a*c+2*b*b}
pairs=list(it.combinations(range(5),2))
pvars=s.symbols('p01 p02 p03 p04 p12 p13 p14 p23 p24 p34')
pdict=dict(zip(pairs,pvars))
def pd(i,j):
 if i==j:return s.Integer(0)
 return pdict[i,j] if i<j else -pdict[j,i]
ss={x[i]:pd(0,i) for i in range(1,5)}
D=s.expand(src[4].subs(ss,simultaneous=True)+sum(z.subs(ss,simultaneous=True)*pd(*k)for k,z in AA.items()))
# actual repaired band X=(1,2,3), Y=(4,0,7*1)
X=(1,2,3);Y=(4,0,1);w=[sum((7 if j==2 else 1)*pd(X[i],Y[j]) for i,j in it.product(range(3),repeat=2)if i+j==n) for n in range(5)]
ww=s.symbols('w0:5')
hd=s.Matrix(7,7,lambda i,j:ww[8-i-j] if 0<=8-i-j<5 else 0).det(method='domain-ge')
H=s.Poly(hd.subs(dict(zip(ww,w)),simultaneous=True),*pvars);D=s.Poly(D,*pvars)
Dterms=[(m,int(co)) for m,co in D.terms()];Hterms=[(m,int(co)) for m,co in H.terms()]
allmons=[m for m in it.product(range(6),repeat=5)if sum(m)==5]
deckmons=[m for m in allmons if sum(i*k for i,k in enumerate(m))%5==0]
# Phase group of order 5^3 in projective action.
phases=[(0,*g,(-sum(g))%5) for g in it.product(range(5),repeat=3)]
perms=list(it.permutations(range(5)))
def parity(q):return sum(q[i]>q[j] for i,j in pairs)%2

def rr(A,p):
 A=np.array(A,dtype=np.int64,copy=True)%p;i=0;piv=[]
 for j in range(A.shape[1]):
  non=np.flatnonzero(A[i:,j])
  if not len(non):continue
  k=i+int(non[0]);A[[i,k]]=A[[k,i]]
  A[i]=(A[i]*pow(int(A[i,j]),-1,p))%p
  factors=A[:,j].copy();factors[i]=0
  A=(A-factors[:,None]*A[i])%p
  piv.append(j);i+=1
  if i==A.shape[0]:break
 return A,piv

def key(U,V,p):
 q=(U[:,None]*V[None,:]-V[:,None]*U[None,:])%p
 pl=tuple(int(q[i,j]) for i,j in pairs)
 v=next(a for a in pl if a)
 return tuple(a*pow(v,-1,p)%p for a in pl)

def chart(U,V,p):
 Q=np.stack([U,V],axis=1)%p
 ij=next((i,j)for i,j in pairs if (int(U[i])*int(V[j])-int(V[i])*int(U[j]))%p)
 T=Q[list(ij)]
 inv=pow(int(T[0,0])*int(T[1,1])-int(T[1,0])*int(T[0,1]),-1,p)
 R=(Q@np.array([[T[1,1],-T[0,1]],[-T[1,0],T[0,0]]])*inv)%p
 return R,ij

def polys(R,mons,p):
 # evaluate all requested degree <=5 monomials on line, as binary coefficient vectors
 pw=np.zeros((5,6,6),dtype=np.int64);pw[:,0,0]=1
 for k in range(1,6):
  pw[:,k,:]=(R[:,0,None]*pw[:,k-1,:]+R[:,1,None]*np.pad(pw[:,k-1,:-1],((0,0),(1,0))))%p
 out=np.zeros((len(mons),6),dtype=np.int64);out[:,0]=1
 mons=np.array(mons,dtype=np.int64)
 for i in range(5):
  f=pw[i,mons[:,i]];new=np.zeros_like(out)
  for j in range(6):new[:,j:]=(new[:,j:]+out[:,:6-j]*f[:,j,None])%p
  out=new
 return out
def evpoly(poly,k,p):
 # small exact integer coefficient terms
 return sum(int(co)*math.prod(pow(v,e,p) for v,e in zip(k,m)) for m,co in poly)%p

def test(p,psi):
 assert pow(psi,5,p)==(-4*pow(27,-1,p))%p!=1
 z=pow(int(s.primitive_root(p)),(p-1)//5,p)
 om=pow(int(s.primitive_root(p)),(p-1)//3,p)
 # gamma=1, explicit special line
 b=3*psi*pow(2,-1,p)%p;c=(1-om)*psi*pow(2,-1,p)%p
 U=np.array([1,0,b,c,-om**2*c],dtype=np.int64)%p
 V=np.array([0,1,0,om,om**2],dtype=np.int64)%p
 assert not (polys(np.stack([U,V],axis=1),[(5,0,0,0,0),(0,5,0,0,0),(0,0,5,0,0),(0,0,0,5,0),(0,0,0,0,5),(1,1,1,1,1)],p) *np.array([1,1,1,1,1,-5*psi])[:,None]).sum(axis=0).__mod__(p).any()
 fam=[{},{}]
 for qi,q in enumerate(perms):
  j=parity(q);u=U[list(q)];v=V[list(q)]
  for ai,a in enumerate(phases):
   fac=np.array([pow(z,a0,p)for a0 in a],dtype=np.int64)
   uu=u*fac%p;vv=v*fac%p
   fam[j].setdefault(key(uu,vv,p),(uu,vv,(qi,ai)))
 assert len(fam[0])==len(fam[1])==2500 and not(set(fam[0])&set(fam[1]))
 # Build actual infinitesimal deck-preserving moduli: 5 coordinate rescalings and Dwork pencil motion.
 # Ambient polynomial deformation by rescaling coordinate i: 5*x_i^5 -5 psi product.
 degmons=[tuple(5*int(i==j)for i in range(5))for j in range(5)]
 Fmons=degmons+[(1,1,1,1,1)]
 rows=[]
 for f in fam:
  rankrows=[];cnt=Counter();ranks=Counter();nonzero=0;deform_zeros=0;zero_labels=[];all_char_seen=set();min_restriction_rank=6
  for k,(uu,vv,label) in sorted(f.items()):
   dv=evpoly(Dterms,k,p);dh=evpoly(Hterms,k,p)
   if not (dv and dh):zero_labels.append(label)
   cnt[(bool(dv),bool(dh))]+=1
   R,ij=chart(uu,vv,p)
   # restrict dF/dx_l, degree4, then multiply by u or v.
   cols=[]
   for l in range(5):
    if l in ij:continue
    A=tuple(4*int(i==l)for i in range(5));B=tuple(int(i!=l)for i in range(5))
    F=polys(R,[A,B],p);v0=(5*F[0]-5*psi*F[1])%p
    cols.extend([v0,np.r_[0,v0[:-1]]])
   J=np.asarray(cols,dtype=np.int64).T
   if len(len0:=rr(J.T,p)[1])!=5:
    ranks[len(len0)]+=1;continue
   rj,piv=rr(J.T,p);free=next(i for i in range(6) if i not in piv)
   ell=np.zeros(6,dtype=np.int64);ell[free]=1
   for i,j in enumerate(piv):ell[j]=-rj[i,free]%p
   assert not (ell@J%p).any()
   Rest=polys(R,deckmons,p);obs=Rest@ell%p
   min_restriction_rank=min(min_restriction_rank,len(rr(Rest,p)[1]))
   if label[1]==0:
    vchar=polys(R,allmons,p)@ell%p
    all_char_seen.update(tuple((m[i]-m[4])%5 for i in range(1,4)) for m,v in zip(allmons,vchar) if v)
   rankrows.append(obs)
   ranks[5]+=1
   if not obs.any():deform_zeros+=1
   # Full polynomial determinant numerator as uninserted zero-mode screen.
   # At least one perturbation direction lifts the obstruction unless this covector is zero.
  M=np.array(rankrows,dtype=np.int64);_,piv=rr(M,p)
  # exact deck invariant Dwork motion and rescaling annihilate obstruction for all tested lines.
  assert not (M[:,[deckmons.index(m)for m in Fmons]]%p).any()
  rows.append(dict(finite_field_joint={str(k):v for k,v in sorted(cnt.items())},normal_jacobian_ranks=dict(ranks),obstruction_covector_zero=deform_zeros,
    joint_zero_labels=sorted(zero_labels),all_character_support_rank=len(all_char_seen),minimum_deck_quintic_restriction_rank=min_restriction_rank,rank_deck_deformation_conditions=len(piv),kernel_dimension=len(deckmons)-len(piv),pivot_monomials=[deckmons[i]for i in piv]))
 return dict(p=p,psi=psi,zeta5=z,omega3=om,component_counts=[len(f)for f in fam],rows=rows)
if __name__=='__main__':
 result=dict(degree5_monomials=len(allmons),deck_invariant_degree5_monomials=len(deckmons),controls=[])
 print('monomials',len(deckmons),flush=True)
 for prime,psi in [(421,9),(541,9),(1201,257)]:
  r=test(prime,psi);result['controls'].append(r);print(r,flush=True)
 result['joint_zero_labels_common_all_primes']=[sorted(set.intersection(*(set(map(tuple,a['rows'][j]['joint_zero_labels'])) for a in result['controls']))) for j in (0,1)]
 (P/'continuous.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
