"""Exact resolution of all ten odd response pole TRACE weights using a highest-weight Gaussian.
Schur twirl to highest weight, B4 slices, D5 traces and single-insertion Gram.
No full off-diagonal sixth-order contraction."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from collections import defaultdict
import sympy as sp
import json
from toe_20261212_three_majorana_gram import gram4
def b4dim(w):
 rho=(7,5,3,1);a=[x+y for x,y in zip(w,rho)]
 d=F(1)
 for x,y in zip(a,rho):d*=F(x,y)
 for i,j in combinations(range(4),2):d*=F(a[i]**2-a[j]**2,rho[i]**2-rho[j]**2)
 assert d.denominator==1;return int(d)
def run(root):
 dat=json.loads((root/'data/toe_20261212_three_insertion_poles_results.json').read_text(encoding='utf-8-sig'))['rows']
 sta=json.loads((root/'data/toe_20261212_triple_resolvent_trace_results.json').read_text(encoding='utf-8-sig'))['rows']
 B=sorted({tuple(x['B5']) for x in dat})
 def dlabel(w):return tuple(w[:4])+(abs(w[4]),w[5])
 D=sorted({dlabel(x['D5']) for x in dat})
 # A highest weight vector of the top B5 irrep is the Slater determinant
 # filling the 16 spinor weights with first coordinate +1.
 # Single & triple Majorana flips of one mode occur 64 times each;
 # three distinct flips occur 8 times each.
 assert 32*64+4960*8==41728
 # Weight slices: at first coordinate equal lambda1 (doubled), B4 highest
 # tail; at lambda1-2, tensor with 9D B4 vector, no nulls at grade1
 # because lambda1>lambda2+2. Fock mult one as prior certified.
 btrace={};slices={}
 for v in B:
  top=b4dim(v[1:5])*(v[5]+1)
  assert v[0] in (13,15)
  assert v[0]-v[1]>2
  n15=top if v[0]==15 else 0
  n13=9*top if v[0]==15 else top
  btrace[v]=64*n15+8*n13;slices[v]=[n15,n13]
 assert sum(s[0] for s in slices.values())==32
 assert sum(s[1] for s in slices.values())==4960
 assert sum(btrace.values())==41728
 dtrace=defaultdict(F)
 for x in sta:dtrace[dlabel(x['weight'])]+=F(x['static_trace'])
 # Each (B5,D5) branch appears once per chirality; aggregate sign.
 edges=sorted({(tuple(x['B5']),dlabel(x['D5']),int(x['gap'])) for x in dat})
 A=[];rhs=[]
 for v in B:A.append([int(a==v) for a,b,g in edges]);rhs.append(btrace[v])
 for w in D:A.append([int(b==w) for a,b,g in edges]);rhs.append(dtrace[w])
 M=sp.Matrix(A);assert len(edges)-M.rank()==1
 # At gap29 the entire D5 spinor image (64 dimensions) is spanned
 # by the orthonormal single Majorana insertions, all at that exact pole.
 # Projection weight of triples onto it is Frobenius norm of cross Gram.
 Q=gram4();cross=F(4*sum(v*v for v in Q.values()),3680**2)
 assert cross>0
 A.append([int(g==29) for a,b,g in edges]);rhs.append(64+cross)
 M=sp.Matrix(A);assert M.rank()==len(edges)
 y=list(sp.linsolve((M,sp.Matrix(rhs))))[0];assert all(x>=0 for x in y)
 pole=defaultdict(F);rows=[]
 for (a,b,g),x in zip(edges,y):
  pole[g]+=F(x);rows.append(dict(B5=a,D5_chirality_aggregated=b,pole=g,trace=str(x)))
 assert sum(pole.values())==41728
 res=sum(v/g for g,v in pole.items());lo=sum(F(x['resolvent_trace_interval'][0]) for x in sta);hi=sum(F(x['resolvent_trace_interval'][1]) for x in sta)
 assert lo<=res<=hi
 return dict(B5_trace_rows=[dict(weight=w,highest_weight_slice_dims=slices[w],trace=btrace[w]) for w in B],
  unresolved_rank_before_single_overlap=1,single_triple_overlap_trace=str(cross),
  all_pole_traces={str(g):str(v) for g,v in sorted(pole.items())},resolved_rows=rows,
  total_trace=41728,exact_resolvent_trace=str(res),numeric_resolvent_trace=float(res),
  old_interval=[float(lo),float(hi)],scope='exact trace of strong-bath inverse across all single/triple insertions, conditional on prior Gram, pole and top-ground certificates. Full operator-valued Gram resolution and H6 not completed.')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
