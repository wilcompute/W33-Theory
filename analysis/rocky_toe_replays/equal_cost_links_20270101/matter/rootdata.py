import itertools as it
from fractions import Fraction as F
from collections import Counter,defaultdict
import numpy as np,sympy as sp
def roots8():
 out=[]
 for i,j in it.combinations(range(8),2):
  for a,b in it.product((-2,2),repeat=2):
   r=[0]*8;r[i]=a;r[j]=b;out.append(tuple(r))
 out.extend(tuple(s) for s in it.product((-1,1),repeat=8) if s.count(-1)%2==0);return sorted(out)
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))/4
def simple(R):
 v=[2**i for i in range(8)];p=[r for r in R if sum(x*y for x,y in zip(r,v))>0];ps=set(p);return [r for r in p if not any(minus(r,s) in ps for s in p)]
def coord(R,S):
 M=sp.Matrix(S).T;out={}
 for r in R:
  v=M.gauss_jordan_solve(sp.Matrix(r))[0];out[r]=tuple(F(int(x.p),int(x.q))for x in v)
 return out
def labels(a,m):
 if not len(a):yield ();return
 for v in range(m//a[0]+1):
  for s in labels(a[1:],m-v*a[0]):yield (v,)+s
