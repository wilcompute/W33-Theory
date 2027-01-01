"""Exact pair-channel spectra from symmetric-group characters (Murnaghan–Nakayama)."""
from functools import lru_cache
from fractions import Fraction
from collections import Counter
from math import factorial,prod
import json
@lru_cache(None)
def part(n,cap=99):
 if n==0:return ((),)
 return tuple((k,)+r for k in range(1,min(n,cap)+1) for r in part(n-k,k))
def cells(lam):return {(i,j) for i,l in enumerate(lam) for j in range(l)}
@lru_cache(None)
def chars(lam,mu):
 if not mu:return int(not lam)
 n=sum(lam);k=mu[0];C=cells(lam);v=0
 for nu in part(n-k):
  D=cells(nu)
  if not D<=C:continue
  strip=C-D
  if any((i+1,j) in strip and (i,j+1) in strip and (i+1,j+1) in strip for i,j in strip):continue
  todo=[next(iter(strip))];seen=set(todo)
  for i,j in todo:
   for p in [(i-1,j),(i+1,j),(i,j-1),(i,j+1)]:
    if p in strip and p not in seen:seen.add(p);todo.append(p)
  if len(seen)!=k:continue
  h=len(set(i for i,j in strip))-1
  v+=(-1)**h*chars(nu,mu[1:])
 return v
def z(mu):return prod(k**a*factorial(a) for k,a in Counter(mu).items())
def go():
 P=part(11);V=(6,5)
 for mu in P:
  a=[1]+[0]*5
  for k in mu:
   for j in range(5,k-1,-1):a[j]+=a[j-k]
  assert chars(V,mu)==a[5]-a[4]
 # Confirm full character orthogonality weighted by conjugacy class.
 assert all(sum(Fraction(chars(lam,mu)*chars(nu,mu),z(mu)) for mu in P)==int(lam==nu) for lam in P for nu in P)
 ans=[];spec=Counter()
 for lam in P:
  m=sum(Fraction(chars(V,mu)**2*chars(lam,mu),z(mu)) for mu in P)
  assert m.denominator==1 and m>=0
  if m:
   d=chars(lam,(1,)*11);c=sum(j-i for i,j in cells(lam));assert Fraction(55*chars(lam,(2,)+(1,)*9),d)==c
   ans.append([lam,int(m),d,c]);spec[c]+=int(m*m)
 assert sum(m*d for lam,m,d,c in ans)==132**2 and sum(spec.values())==27
 residues=Counter()
 for v,m in spec.items():residues[v%3]+=m
 assert residues=={0:6,1:13,2:8}
 return dict(character_orthogonality_checks=len(P)**2,components=ans,eigenvalue_multiplicities=dict(sorted(spec.items())),residue_3_multiplicities=dict(sorted(residues.items())),natural_equal_Weyl_phase_multiplicities=False)
if __name__=='__main__':
 a=go();print(json.dumps(a,indent=2));open('spectrum.json','w').write(json.dumps(a,indent=2)+'\n')
