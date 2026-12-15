"""Canonical rational primary components of native octagon 2-cell Hessian.
Test for rank14 quotient and refine by marked involution."""
import json,numpy as np,sympy as sp,itertools as it
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
P=Path(__file__).parent
def main():
 E,M,adj,L=graph();a=json.loads((P/'toe_20261215_native_marked_symmetry_results.json').read_text())
 # exact cycle coordinates from previous canonical BFS (same edge order).
 par={0:None};Q=[0];T=set()
 for u in Q:
  for v,i in adj[u]:
   if v not in par:par[v]=u;Q.append(v);T.add(E[i])
 extra=[i for i,e in enumerate(E) if i not in M and e not in T];assert extra==a['cycle_basis_edges']
 def path(u,v):
  x=[u];y=[v]
  while par[x[-1]] is not None:x.append(par[x[-1]])
  while par[y[-1]] is not None:y.append(par[y[-1]])
  z=next(t for t in x if t in y);return x[:x.index(z)+1]+y[:y.index(z)][::-1]
 Z=np.zeros((160,78),int);ix={e:i for i,e in enumerate(E)}
 for j,i in enumerate(extra):
  u,v=E[i];Z[i,j]=1;p=path(v,u)
  for c,d in zip(p,p[1:]):Z[ix[tuple(sorted((c,d)))],j]=1 if c<d else -1
 H=L.T@L;Hz=(H@Z)[extra];assert np.array_equal(Z@Hz,H@Z)
 # positive definite on cycle space, G-self adjoint.
 G=Z.T@Z;assert np.array_equal(G@Hz,Hz.T@G)
 # involution central operator = 4I+9S for group order2 class sums.
 C=np.array(a['central_operator']);S=(C-4*np.eye(78,dtype=int))//9
 assert np.array_equal(9*S+4*np.eye(78,dtype=int),C)
 assert np.array_equal(S@S,np.eye(78,dtype=int)) and np.array_equal(S@Hz,Hz@S)
 # use exact rational diagonalization of involution first, smaller polynomials.
 Ms=sp.Matrix(S);H0=sp.Matrix(Hz);rows=[]
 for sign in [1,-1]:
  N=sp.Matrix.hstack(*(Ms-sign*sp.eye(78)).nullspace());ind=list(N.T.rref()[1]);assert len(ind)==N.shape[1]
  B=N[ind,:].inv()*(H0*N)[ind,:];assert N*B==H0*N
  x=sp.symbols('x');F=sp.factor_list(B.charpoly(x).as_expr())[1]
  for f,m in F:
   q=sp.Poly(f,x);rows.append({'involution':sign,'degree':q.degree(),'multiplicity':m,'dimension':q.degree()*m,'factor':str(q.as_expr())})
  print('sign',sign,[(r['degree'],r['multiplicity'],r['dimension']) for r in rows if r['involution']==sign],flush=True)
 # list all sums of full canonical rational primary components at dimension exactly14.
 dims=[r['dimension'] for r in rows];sol=[[]]
 for i,d in enumerate(dims):sol += [q+[i] for q in sol if sum(dims[j] for j in q)+d<=14]
 good=[q for q in sol if sum(dims[j] for j in q)==14]
 return {'cycle_rank':78,'octagon_count':len(L),'octagon_hessian_primary_components':rows,'rank14_joint_primary_choices':good,'scope':'canonical commuting marked-involution/Hessian rational primary decomposition. A union is invariant but not unique unless singled out; no identification with Jacobian or its polarization.'}
if __name__=='__main__':(P/'toe_20261215_octagon_spectral_quotient_results.json').write_text(json.dumps(main(),indent=2)+'\n')
