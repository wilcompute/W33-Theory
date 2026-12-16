"""Metric-correct projected Hamiltonians on actual marked zero-mode space.
Finite-prime rank lower bounds certify exact real compact Lie algebra ranks.
Gauge transform maps real hopping iH to real metric-skew matrices."""
import itertools as it,json,numpy as np
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
from toe_20261215_spectral_channel_bridge import rr,p
from toe_20261215_spectral_operator_completion import inv
P=Path(__file__).parent
class Space:
 def __init__(self,n):self.n=n;self.B=[];self.pv=[];self.mat=[];self.cert=[]
 def insert(self,A,tag):
  v=A.ravel().copy()%p
  # echelon basis, pivots sorted by insertion (not necessarily numerical order)
  for q,b in zip(self.pv,self.B):
   if v[q]:v=(v-v[q]*b)%p
  ix=np.flatnonzero(v)
  if not len(ix):return False
  q=int(ix[0]);v=v*pow(int(v[q]),-1,p)%p;self.pv.append(q);self.B.append(v);self.mat.append(A%p);self.cert.append(tag);return True
def bracket(a,b):return (a@b-b@a)%p
def close(space,gens,target):
 i=0
 while i<len(space.mat) and len(space.mat)<target:
  a=space.mat[i]
  for j,b in enumerate(gens):
   space.insert(bracket(b,a),['bracket',j,i])
   if len(space.mat)==target:break
  i+=1
 return len(space.mat)
def main():
 E,M,*_=graph();d=json.loads((P/'toe_20261215_spectral_channel_bridge_results.json').read_text());L=np.array(d['left_kernel_frame']);R=np.array(d['right_kernel_frame']);G1=L@L.T;G2=R.T@R;G=np.zeros((24,24),int);G[:12,:12]=G1;G[12:,12:]=G2
 assert len(rr(G)[1])==24
 U=inv(G1);V=inv(G2);A=[];S=[];edges=[]
 for e,(a,b) in enumerate(E):
  if e in M:continue
  k=np.outer(L[:,a],R[b-40]);h=np.zeros((24,24),int);h[:12,12:]=U@k%p;h[12:,:12]=-V@k.T%p
  assert not np.any((h.T@G+G@h)%p);A.append(h%p);q=h.copy();q[12:,:12]*=-1;assert not np.any((q.T@G-G@q)%p) and not np.trace(q)%p;S.append(q%p);edges.append(e)
 so=Space(24);ind=[]
 for e,h in zip(edges,A):
  if so.insert(h,['edge',e]):ind.append(h)
 initial=len(ind);assert initial==66
 assert close(so,ind,276)==276
 print('real hopping Lie rank',len(so.mat),'initial',initial,flush=True)
 # Single independently phase-shifted hopping. In gauge transformed coordinates
 # this supplies i times a real G-self-adjoint traceless matrix. Brackets
 # with real skew matrices preserve this real vector space.
 sy=Space(24);idx=next(i for i,h in enumerate(S) if np.any(h));sy.insert(S[idx],['phase_edge',edges[idx]])
 assert close(sy,ind,299)==299
 print('one phase control symmetric traceless rank',len(sy.mat),'edge',edges[idx],flush=True)
 return {'prime':p,'dimension':24,'metric_det_mod_p':int(__import__('sympy').Matrix(G).det()%p),'metric_left':G1.tolist(),'metric_right':G2.tolist(),'real_hopping_generator_rank':initial,'real_hopping_Lie_rank':276,'phase_edge':edges[idx],'one_extra_quadrature_rank':299,'combined_rank':575,'real_algebra':'so(24)','one_extra_quadrature_algebra':'su(24)','so_certificate':so.cert,'symmetric_certificate':sy.cert,'independent_generator_edges':[z[1] for z in so.cert[:initial]],'scope':'exact projected orthogonal zero-mode Hamiltonians; real hopping after bipartite gauge generates so(24); adding one phase quadrature gives su(24). Rank mod p lower bound for rational bracket words; dimensions upper bounded by real metric skew/self-adjoint traceless. Spectral gap and adiabatic leakage not included.'}
if __name__=='__main__':(P/'toe_20261215_hermitian_native_control_results.json').write_text(json.dumps(main(),indent=2)+'\n')
