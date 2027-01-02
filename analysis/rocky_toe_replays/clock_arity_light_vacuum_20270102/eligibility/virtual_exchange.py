"""Exact full-Fock virtual defect coefficients and shortest recolor schedules."""
from dynamic_triples import geometry
import numpy as np, sympy as S,itertools as it,math,json
from pathlib import Path
from fractions import Fraction

def two_dimers_resolvent():
 L=S.Matrix([[2,-1,-1,0],[-1,2,0,-1],[-1,0,1,0],[0,-1,0,1]])
 # canonical A0,A1,B0,B1; path B0-A0-A1-B1.
 states=list(it.combinations(range(4),2));ix={tuple(c):i for i,c in enumerate(states)}
 H=S.zeros(6)
 for i,c in enumerate(states):
  x=sum(1<<j for j in c)
  H[i,i]=sum(L[j,j]for j in c)
  for a,b in it.combinations(range(4),2):
   if L[a,b] and ((x>>a)^(x>>b))&1:
    y=x^(1<<a)^(1<<b);d=tuple(j for j in range(4)if y>>j&1)
    sign=(-1)**((x&((1<<b)-(1<<(a+1)))).bit_count())
    H[ix[d],i]+=L[a,b]*sign
 assert H==H.T
 # filled symmetric dimer orbitals (A0+B0)/sqrt2, (A1+B1)/sqrt2
 V=S.Matrix([[1,0],[0,1],[1,0],[0,1]])/S.sqrt(2)
 phi=S.Matrix([V.extract(c,(0,1)).det()for c in states])
 assert (phi.T*phi)[0]==1 and H.det()!=0
 r1=S.simplify((phi.T*H.inv()*phi)[0]);r2=S.simplify((phi.T*H.inv()**2*phi)[0])
 assert r1==S.Rational(3,2) and r2==S.Rational(5,2)
 return dict(fock_dimension=6,H=H.tolist(),ground_phi=[str(x)for x in phi],R1=str(r1),R2=str(r2))

def neighbours(x):
 n=len(x)
 for j in range(n):
  p=j//3*3;allowed=set(range(n))-set(x[p:p+3])
  for z in allowed:
   y=list(x);y[j]=z;yield tuple(y)
def counts(n):
 start=tuple(range(n));pairs=[]
 targets={}
 for i,j in it.combinations(range(n),2):
  x=list(start);x[i],x[j]=x[j],x[i];targets[tuple(x)]=(i,j)
 c2={k:0 for k in targets};c3={k:0 for k in targets}
 # enumerate all shortest paths through non-injective interiors only.
 for a in neighbours(start):
  for b in neighbours(a):
   if b in c2:c2[b]+=1
   if len(set(b))==n:continue
   for c in neighbours(b):
    if c in c3:c3[c]+=1
 for x,(i,j)in targets.items():
  same=i//3==j//3
  assert c2[x]==(0 if same else 2)
  if same:assert c3[x]==2*(n-3)
  pairs.append(dict(i=i,j=j,same_triple=same,second_paths=c2[x],third_paths=c3[x],
      leading_order=3 if same else 2,coefficient_without_t_powers=5*(n-3)if same else 3))
 return dict(N=n,pairs=len(pairs),histories=pairs)

def gap():
 out=[]
 for N in (6,9,12,30,60,120):
  A=np.ones((N,N))
  for i in range(0,N,3):A[i:i+3,i:i+3]=0
  L=np.diag(A.sum(axis=1))-A;e=np.linalg.eigvalsh(L)
  want=sorted([0]+[N-3]*(2*N//3)+[N]*(N//3-1))
  assert np.max(abs(e-want))<1e-8
  out.append(dict(N=N,base_laplacian_gap=float(e[1]),J_unit_effective_interchange_gap=3*(N-3)/N**2))
 return out

def main():
 r=two_dimers_resolvent()
 # sympy integers for JSON
 r['H']=[[int(x)for x in row]for row in r['H']]
 out=dict(resolvent=r,path_counts=[counts(n)for n in (6,9,12)],exchange_gap=gap())
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS exact CAR resolvent R1=3/2, R2=5/2; all swap targets N=6,9,12.')
if __name__=='__main__':main()
