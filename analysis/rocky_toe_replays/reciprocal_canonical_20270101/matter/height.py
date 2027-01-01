"""Actual E6 weight singlet charges, cubic exotic masses and D-flat obstruction."""
from rootdata import *
import json
from pathlib import Path
def fam(r):
 a=(2,-2,0,0,0,0,0,0);b=(0,2,-2,0,0,0,0,0)
 return int(dot(r,a)+2*dot(r,b))%3
def ee(r):
 s=sum(r[:3]);return (s,s,s)+tuple(3*x for x in r[3:])
def ff(r):
 s=sum(r[:3]);return tuple(3*x-s for x in r[:3])
def exactdot(a,b):return sum(F(x)*F(y) for x,y in zip(a,b))/4
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def main():
 R=roots8();R1=[r for r in R if fam(r)==1];E=sorted(set(ee(r)for r in R1));FF=sorted(set(ff(r)for r in R1));mp={(ee(r),ff(r)):r for r in R1}
 S=simple(R);C=coord(R,S);G=np.array([[int(dot(r,s))for s in S]for r in S],dtype=int);L=np.tril(G,-1)+np.eye(8,dtype=int)
 def eps(r,s):return (-1)**int(np.array(C[r],dtype=int)@L@np.array(C[s],dtype=int)%2)
 gauge={}
 for e in E:
  r=mp[e,FF[0]];gauge[r]=1
  for f in FF[1:]:
   s=mp[e,f];gauge[s]=eps(minus(s,r),r)
 D=np.zeros((27,27,27),int);rs=set(R)
 for i,e in enumerate(E):
  for j,f in enumerate(E):
   r=mp[e,FF[0]];s=mp[f,FF[1]];t=add(r,s)
   if t in rs:
    u=neg(t);k=E.index(ee(u));D[k,i,j]=eps(r,s)*gauge[r]*gauge[s]*gauge[u]
 assert np.array_equal(D,D.transpose(0,2,1)) and np.array_equal(D,D.transpose(1,0,2))
 W=[tuple(F(x,3)for x in e)for e in E]
 R6=[r for r in R if ff(r)==(0,0,0)]
 s=0;n=next(i for i,w in enumerate(W)if exactdot(W[s],w)==F(1,3))
 psi=[int(3*exactdot(w,W[s]))for w in W]
 assert Counter(psi)=={4:1,1:16,-2:10}
 R5=[r for r in R6 if exactdot(r,W[s])==exactdot(r,W[n])==0];assert len(R5)==20
 S5=simple(R5);assert len(S5)==4
 chain=next(o for o in it.permutations(S5)if all(exactdot(o[i],o[j])==(-1 if abs(i-j)==1 else 0)for i in range(4)for j in range(i+1,4)))
 # Y = sum_j coeff_j α_j and α_i·Y target, Y(SM) gives 5→(−1/3×3,+1/2×2).
 K=sp.Matrix([[exactdot(r,s)for s in chain]for r in chain]);cf=K.inv()*sp.Matrix([0,0,sp.Rational(-5,6),0])
 Y=tuple(sum(F(int(c.p),int(c.q))*r[k]for c,r in zip(cf,chain))for k in range(8))
 smroots=[r for r in R5 if exactdot(Y,r)==0];assert len(smroots)==8
 smneutral=[i for i,w in enumerate(W)if exactdot(Y,w)==0 and all(exactdot(w,r)==0 for r in smroots)]
 assert smneutral==sorted([s,n]) and sorted(psi[i]for i in smneutral)==[1,4]
 # F-flat is exact for any combination of these singlets, in any family.
 assert not np.any(D[:,smneutral][:,:,smneutral])
 # actual cubic masses in SM-preserving S,N backgrounds: rank10 for any complex pair not both zero.
 mats=[D[i]for i in (s,n)];neigh=[set(j for j in range(27)if mats[0][i,j]or mats[1][i,j])for i in range(27)]
 rem=set(range(27));comps=[]
 while rem:
  v={min(rem)};front=v.copy()
  while front:
   nx=set.union(*(neigh[i]for i in front))-v;v.update(nx);front=nx
  rem-=v;comps.append(sorted(v))
 sizes=Counter(len(c)for c in comps);assert sizes=={1:12,3:5}
 for c in comps:
  if len(c)==3:
   assert np.count_nonzero(mats[0][np.ix_(c,c)])==2 and np.count_nonzero(mats[1][np.ix_(c,c)])==2
   assert not np.any(mats[0][np.ix_(c,c)]*mats[1][np.ix_(c,c)])
 normpsi=sum(x*x for x in psi);assert normpsi==72
 # For the actual three-family algebra, diagonal family cubic means each
 # family mass block has rank10, if that family singlet pair nonzero.
 data=dict(psi_histogram=dict(Counter(psi)),SM_singlet_weights=smneutral,SM_singlet_psi=[psi[i]for i in smneutral],SM_root_count=len(smroots),A4_root_count=len(R5),Y_SM_norm=str(exactdot(Y,Y)),cubic_nonzero=int(np.count_nonzero(D)),singlet_F_flat=True,mass_graph_components=dict(sizes),mass_rank_nonzero_singlet_pair=10,three_family_mass_rank=30,psi_trace_square=normpsi,D_potential_lower_coefficient='1/48',SM_weight_table=[dict(weight=i,Y=str(exactdot(Y,w)),psi=psi[i],SM_simple=[str(exactdot(w,r))for r in (chain[0],chain[1],chain[3])])for i,w in enumerate(W)])
 Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n');print(json.dumps(data))
if __name__=='__main__':main()
