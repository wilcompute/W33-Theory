"""Channel probability from connected positive exchange, not a free amplitude."""
import itertools,json
from pathlib import Path
import numpy as np
from star_clock import space,graph
from fractions import Fraction as F

def build(m,edges):
 L=np.zeros((m,m))
 for i,j,w in edges:L[i,i]+=w;L[j,j]+=w;L[i,j]-=w;L[j,i]-=w
 return L

def direct(aux):
 n=4;H,Z,L,g,E,R,site=space(n,graph(n));A=.2;B=.8;rx=site(0);ry=site(1);oc=B*(rx-.25)
 av,Q=np.linalg.eigh(aux);assert abs(av[0])<1e-10
 if Q[0,0]<0:Q[:,0]*=-1
 ground=Q[:,0];D=1-ry
 s0=np.zeros((5,len(H),len(H)));s0[0]=g
 P=Q.T@np.diag([1.,0.,0.,0.,0.])@Q
 def V(a):return np.einsum('ij,jab,ab->iab',P,a,D)+a*(ry-A-B*.25)
 def RR(a):return np.stack([R(a[j],av[j]if j else 0.)for j in range(5)])
 w=RR(V(s0));d1=-2*np.sum(oc*s0*w);d2=np.sum(oc*w*w)+2*np.sum(oc*s0*RR(V(w)))
 b=B*(ry-.25);w0=R(b*g);base=np.sum(w0*oc*w0)+2*np.sum(oc*g*R(b*w0));pred=base
 for i in range(1,5):
  u=R(D*g,av[i]);pred+=P[i,0]**2*(np.sum(u*oc*u)+2*np.sum(oc*g*R(D*u)))
 assert abs(d1+2*np.sum(oc*g*w0))<1e-10 and abs(d2-pred)<1e-10
 return dict(gap=float(av[1]),ground_center_probability=float(abs(ground[0])**2),first=d1,second=d2,frozen_second=base,excited_response=d2-base,max_residual=abs(d2-pred),mode_weight_sum=float(np.sum(P[1:,0]**2)))

def main():
 pairs=list(itertools.combinations(range(5),2));total=0;mingap=10.;topology={}
 for mask in range(1<<10):
  edges=[(i,j,1.)for k,(i,j)in enumerate(pairs)if mask>>k&1]
  L=build(5,edges);es=np.linalg.eigvalsh(L)
  if es[1]<1e-10:continue
  total+=1;mingap=min(mingap,es[1]);topology[len(edges)]=topology.get(len(edges),0)+1
  val,Q=np.linalg.eigh(L);assert np.max(abs(Q[:,0]**2-.2))<1e-10
 assert total==728
 rng=np.random.default_rng(730);tests=[]
 raw=[[(0,i,1.)for i in range(1,5)],[(i,(i+1)%5,1.)for i in range(5)],[(i,j,1.)for i,j in pairs]]
 for _ in range(12):
  e=[(0,i,float(rng.uniform(.1,3)))for i in range(1,5)]
  e += [(i,j,float(rng.uniform(.1,3)))for i,j in itertools.combinations(range(1,5),2)if rng.random()<.45]
  raw.append(e)
 for e in raw:
  a=direct(build(5,e));assert abs(a['ground_center_probability']-.2)<1e-12 and abs(a['mode_weight_sum']-.16)<1e-12
  tests.append(dict(edges=e,**a))
 # No degree compensation: -adjacency ground = half center probability.
 adj=np.zeros((5,5));adj[0,1:]=adj[1:,0]=1
 e,V=np.linalg.eigh(-adj);assert abs(V[0,0]**2-.5)<1e-12
 A=F(1,2);B=1-A;P=F(1,4);ss=B*P/(A+B*P);beta=F(1,2)+(F(3,4)-F(1,2))/ss
 assert beta==F(7,4)
 out=dict(connected_five_graphs=total,by_edge_count=topology,minimum_graph_gap=float(mingap),full_weighted_selector_tests=tests,bare_adjacency_center_probability=.5,bare_adjacency_conditional_beta=str(beta),scope='One token on supplied five-channel graph, uniform Laplacian ground from actual positive swap projectors, distinguished center gate supplied. Finite exact source and weighted selector response.')
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS all connected five-vertex graphs and weighted selector response',total,len(tests))
if __name__=='__main__':main()
