"""Two-sheet Heawood covers: coherent degree-preserving rewiring and filled-band dressing."""
import numpy as np,json
from pathlib import Path
from cover import exact
from vacuum import plane

def ground(B,m=1.,h=.5):
 # Canonical occupied graph basis, positive with respect to filled lower sites.
 X=B.T@B;l,U=np.linalg.eigh(X);r=np.sqrt(m*m+h*h*l.clip(0))
 T=h*B@((U/(m+r))@U.T)
 gram=np.eye(len(B))+T.T@T;v,W=np.linalg.eigh(gram)
 V=np.vstack([T,np.eye(len(B))])@((W/v**.5)@W.T)
 assert np.linalg.norm(V.T@V-np.eye(len(B)))<1e-10
 H=np.block([[m*np.eye(len(B)),-h*B],[-h*B.T,-m*np.eye(len(B))]])
 assert np.linalg.norm(H@V-V@(V.T@H@V))<1e-10
 return -float(r.sum()),V

def calc():
 B=plane(2);edges,D,C,F,k,chords,info=exact(B,6);n=len(B);r=len(chords);N=1<<r
 # All gauge-equivalence classes of binary-sheet permutations. Tree fixed.
 E0,V0=ground(B); energies=[]; frames=[];negative_hex=[]
 for x in range(N):
  A=B.copy();s=np.ones(len(edges),int)
  for j,e in enumerate(chords):
   if x>>j&1:
    u,v=edges[e];A[u,v-n]=-A[u,v-n];s[e]=-1
  E,V=ground(A);energies.append(E-E0);frames.append(V)
  negative_hex.append(int(np.count_nonzero((C@(s<0).astype(int))%2)))
  # direct lift via character decomposition: even spectrum unchanged, odd = A
  L=np.block([[(B+A)//2,(B-A)//2],[(B-A)//2,(B+A)//2]])
  assert np.all(L.sum(0)==3) and np.all(L.sum(1)==3)
  e2,_=ground(L);assert abs(e2-(E+E0))<1e-9
  # Character B has singular value d iff voltage trivial: graph connected iff x != 0.
  if x: assert np.linalg.svd(A,compute_uv=False)[0]<3-1e-9
  else: assert abs(np.linalg.svd(A,compute_uv=False)[0]-3)<1e-12
 en=np.array(energies);assert np.all(en[1:]>0)
 # Joint graph-controlled fermion vacuum plus elementary (tree-gauge) chord
 # sheet transpositions. Each hop exchanges exactly two physical edges.
 bare=np.zeros((N,N));dressed=bare.copy();overlaps=[]
 for x in range(N):
  for j in range(r):
   y=x^(1<<j)
   if y<x:continue
   ov=float(np.linalg.det(frames[x].T@frames[y]));assert 0<ov<=1+1e-10
   bare[x,y]=bare[y,x]=1;dressed[x,y]=dressed[y,x]=ov;overlaps.append(ov)
 # Gap from filled-band to particle-hole sector in the full graph + matter unperturbed model.
 sep=2.-float(en.max());assert sep>0
 values=[]
 for g in [0.0001,.001,.01,.05,.1,.5,2]:
  row={'graph_hopping':g}
  for mode,A in [('bare',bare),('dressed',dressed)]:
   val,vec=np.linalg.eigh(np.diag(en)-g*A);p=np.square(vec[:,0])
   row[mode]=dict(connected_probability=float(1-p[0]),energy=float(val[0]),gap=float(val[1]-val[0]),mean_frustrated_apartments=float(p@negative_hex),inverse_participation=float(np.sum(p*p)))
  # Spectral perturbation bound for actual joint model projected effective
  # ground energy: Schur complement denominator at least 2m - g*r for ground.
  if g*r<1:
   # full joint e <= min projected e by Ritz; lower >= min projected e - ||QVP||²/(2m-gr).
   # Orthogonal residual of an elementary transition is sqrt(1-overlap²).
   # Triangle inequality on the eight shift operators bounds QHP.
   c=g*r*np.sqrt(1-min(overlaps)**2);den=2-g*r
   eps=c*c/den
   row['full_ground_energy_lower_offset_from_projected']=-float(eps)
   pq=(c/den)**2
   delta=min(1.,eps/row['dressed']['gap'])
   p0=1-row['dressed']['connected_probability']
   # Resolvent equation bounds Q weight; Rayleigh quotient bounds excited P weight.
   # graph projector commutes P and Q, so squared amplitudes add.
   row['full_ground_connected_probability_lower']=float(max(0,1-(min(1,np.sqrt(p0)+np.sqrt(delta)))**2-pq))
   row['full_matter_excited_weight_upper']=float(pq)
  values.append(row)
 histogram={}
 for k in sorted(set(negative_hex)):
  vals=en[np.array(negative_hex)==k]
  histogram[str(k)]=dict(count=len(vals),minimum=float(vals.min()),maximum=float(vals.max()))
 return dict(classes=N,connected_classes=N-1,chord_switches=N*r//2,filled_band_gap_min=2.,unperturbed_vacuum_band_separation=sep,static_defect_min=float(en[1:].min()),static_defect_max=float(en.max()),minimum_overlap=min(overlaps),maximum_overlap=max(overlaps),histogram=histogram,coherent_ground_states=values)
if __name__=='__main__':
 a=calc();Path(__file__).with_suffix('.json').write_text(json.dumps(a,indent=2)+'\n',encoding='utf-8');print({k:v for k,v in a.items() if k not in ('coherent_ground_states','histogram')});print(a['coherent_ground_states'])
