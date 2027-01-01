"""Native finite E8 holonomies and the family order-five lock."""
import numpy as np, sympy as sp, itertools as it, json
from collections import defaultdict,Counter
from pathlib import Path
from fractions import Fraction as F

def roots8():
 out=[]
 for i,j in it.combinations(range(8),2):
  for a,b in it.product((-2,2),repeat=2):
   r=[0]*8;r[i]=a;r[j]=b;out.append(tuple(r))
 out.extend(tuple(s) for s in it.product((-1,1),repeat=8) if s.count(-1)%2==0)
 assert len(set(out))==240
 return sorted(out)
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def dot(a,b):
 q=sum(x*y for x,y in zip(a,b));assert q%4==0
 return q//4
def simple(roots):
 v=[2**i for i in range(8)];pos=[r for r in roots if sum(x*y for x,y in zip(r,v))>0];ps=set(pos)
 return [r for r in pos if not any(minus(r,s) in ps for s in pos)]
def coord(roots,S):
 # S: rows doubled coordinates; solve using exact rational.
 M=sp.Matrix(S).T
 out={}
 for r in roots:
  v=M.gauss_jordan_solve(sp.Matrix(r))[0]
  out[r]=tuple(F(int(x.p),int(x.q)) for x in v)
 return out
def e8_data():
 R=roots8();S=simple(R);assert len(S)==8
 G=np.array([[dot(r,s) for s in S] for r in S],dtype=int)
 assert round(np.linalg.det(G))==1
 C=coord(R,S);C={r:np.array([int(x) for x in v],int) for r,v in C.items()}
 assert all(tuple(C[r]@np.array(S))==r for r in R)
 L=np.tril(G,-1)+np.eye(8,dtype=int)
 idx={r:i+8 for i,r in enumerate(R)};zero=(0,)*8;weights=[zero]*8+R
 actions={}
 for r in R:
  a=C[r];ts=[[] for i in range(248)]
  for i,s in enumerate(S):
   d=-dot(r,s)
   if d:ts[i].append((idx[r],d))
  for s in R:
   i=idx[s]
   eps=(-1)**int(a@L@C[s]%2)
   if s==neg(r): ts[i]=[(k,int(eps*x)) for k,x in enumerate(a) if x]
   elif plus(r,s) in idx:ts[i]=[(idx[plus(r,s)],eps)]
  actions[r]=ts
 return R,S,G,C,idx,weights,actions
def family_classes():
 return [p for p in it.combinations_with_replacement(range(5),3) if sum(p)%5==0]
def labels(a,m):
 if not len(a):yield ();return
 for v in range(m//a[0]+1):
  for s in labels(a[1:],m-v*a[0]):yield (v,)+s
def gvalues(n,K=10000):
 # tail bound 1/(4 K^4), numerical summation errors well below the certified gaps.
 k=np.arange(1,K+1,dtype=float)
 return np.array([np.sum(np.cos(2*np.pi*k*x/n)/k**5) for x in range(n)])
def atan_interval(d,J=24):
 x=F(1,d);z=sum((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(J)); zz=z+(-1)**J*x**(2*J+1)/F(2*J+1)
 return min(z,zz),max(z,zz)
def pi_interval():
 a,b=atan_interval(5);c,d=atan_interval(239);return 16*a-4*d,16*b-4*c
def outward(lo,hi,scale=10**18):
 return F((lo*scale).__floor__(),scale),F((hi*scale).__ceil__(),scale)
def cos_endpoint_interval(x,J=18):
 z=sum((-1)**k*x**(2*k)/F(__import__("math").factorial(2*k)) for k in range(J)); zz=z+(-1)**J*x**(2*J)/F(__import__("math").factorial(2*J))
 return min(z,zz),max(z,zz)
def g_intervals(n,K=120):
 # Rational Machin pi enclosure, alternating cos remainder, integral tail.
 pl,pu=outward(*pi_interval());S=[sum(F(1,k**5) for k in range(1,K+1) if k%n==j) for j in range(n)];tail=F(1,4*K**4)
 ci=[]
 for j in range(n):
  r=min(j,n-j);lo,hi=2*pl*r/n,2*pu*r/n
  # monotonicity valid up to actual pi; at j=n/2 cos is exactly -1.
  if 2*r==n:ci.append((F(-1),F(-1)))
  else:ci.append(outward(cos_endpoint_interval(hi)[0],cos_endpoint_interval(lo)[1]))
 return [outward(sum(S[j]*ci[j*x%n][0] for j in range(n))-tail,sum(S[j]*ci[j*x%n][1] for j in range(n))+tail) for x in range(n)]
def weighted_interval(h,g):
 return sum(int(v)*b[0] for v,b in zip(h,g)),sum(int(v)*b[1] for v,b in zip(h,g))
def main():
 R=roots8();S=simple(R);C=coord(R,S);M=np.array([list(map(int,C[r])) for r in R]);marks=np.max(M,axis=0)
 a=(2,-2,0,0,0,0,0,0);b=(0,2,-2,0,0,0,0,0)
 R6=[r for r in R if dot(r,a)==dot(r,b)==0];S6=simple(R6)
 P=[tuple(F(sum(r[:3]),3) for _ in range(3))+tuple(F(x) for x in r[3:]) for r in R]
 C6=coord(P,S6);top=max(R6,key=lambda r:sum(C6[tuple(map(F,r))]));i=C6[tuple(map(F,top))].index(3)
 fam=lambda r,a=a,b=b:(dot(r,a)+2*dot(r,b))%3
 ec={r:C6[p][i]/3 for p,r in zip(P,R)}
 assert Counter(ec[r]%1 for r in R if fam(r)==1)=={F(0):27,F(1,3):27,F(2,3):27}
 N=15;famturn=(2,-2,0)
 phases=[N*(ec[r]+F(sum(f*x for f,x in zip(famturn,r[:3])),10)) for r in R]
 assert all(p.denominator==1 for p in phases)
 cand=np.bincount([int(p)%N for p in phases],minlength=N)
 e8=[]
 for n in (3,5,15):
  L=np.array(list(labels(list(marks),n)));H=np.array([np.bincount(x,minlength=n) for x in (M@L.T%n).T])
  E=H@gvalues(n);O=np.argsort(E); gi=g_intervals(n); intervals=[weighted_interval(h,gi) for h in H]; assert intervals[O[0]][1]<min(intervals[k][0] for k in O[1:])
  d=dict(order=n,classes=len(L),best_labels=L[O[0]].tolist(),best_energy=float(E[O[0]]),best_centralizer=int(H[O[0],0]+8),best_gap=float(E[O[1]]-E[O[0]]),certified_gap_lower=float(min(intervals[k][0] for k in O[1:])-intervals[O[0]][1]))
  if n==15:
   idxs=np.where(np.all(H==cand,axis=1))[0]; assert len(idxs)==1
   j=idxs[0]; assert sum(intervals[k][1]<intervals[j][0] for k in range(len(L)))==3; assert sum(intervals[k][0]>intervals[j][1] for k in range(len(L)))==len(L)-4;d.update(candidate_histogram=cand.tolist(),candidate_labels=L[j].tolist(),candidate_energy=float(E[j]),candidate_rank=int(sum(E<E[j]-1e-12)+1),candidate_centralizer=int(cand[0]+8),lowest_classes=[dict(labels=L[k].tolist(),energy=float(E[k]),centralizer=int(H[k,0]+8)) for k in O[:10]])
  e8.append(d)
 assert e8[-1]["candidate_rank"]==4 and e8[-1]["best_centralizer"]==80
 assert abs(e8[0]["best_energy"]-e8[-1]["best_energy"])<1e-12
 g=gvalues(5);A,B,C=g[:3];assert A>B>C
 classes=[]
 q,u=14,5
 for p in family_classes():
  hm=np.bincount([(3*x)%5 for x in p],minlength=5);hf=np.bincount([(x-y)%5 for x,y in it.permutations(p,2)],minlength=5)
  # exact root grade histogram: 27 E6 weights per grade-plus family
  # family-only torsion projector on actual E8 with integer cocharacter representative.
  pp=np.array(p,dtype=int);pp[-1]-=int(sum(pp)) # sums to zero; modulo5 unchanged
  tors=[F(sum(x*y for x,y in zip(pp,r[:3])),10) for r in R]
  assert all((5*x).denominator==1 for x in tors)
  central=8+sum(t%1==0 for t in tors)
  r6zero=sum(t%1==0 and fam(r)==0 for t,r in zip(tors,R))
  mixzero=sum(t%1==0 and fam(r)==1 for t,r in zip(tors,R))
  E=(q/9)*(hm@g)+u*(hf@g)
  classes.append(dict(phases=list(p),matter_histogram=hm.tolist(),family_root_histogram=hf.tolist(),ideal_energy=float(E),centralizer=int(central),grade_plus_invariant=int(mixzero)))
 best=min(classes,key=lambda x:x["ideal_energy"])
 assert best["phases"]==[0,2,3] and best["centralizer"]==134 and best["grade_plus_invariant"]==27
 # Joint independent order-dividing-three E6 and order-dividing-five family alcoves.
 emarks=tuple(map(int,C6[tuple(map(F,top))]));ew=sorted(set(C6[p] for p,r in zip(P,R) if fam(r)==1));er=[C6[tuple(map(F,r))]for r in R6];g15=gvalues(15);gi15=g_intervals(15);pairs=[]
 for l in labels(emarks,3):
  ph=[sum(x*y for x,y in zip(w,l)) for w in ew];pr=[sum(x*y for x,y in zip(w,l)) for w in er]
  if not all(x.denominator==1 for x in ph):continue
  # Simply connected E6 cocharacter condition on the 27.
  hh=np.bincount([int(x)%3 for x in ph],minlength=3); rh=np.bincount([int(x)%3 for x in pr],minlength=3)
  for p in family_classes():
   h=np.zeros(15,dtype=np.int64)
   for a,v in enumerate(hh):
    for b in p:h[(5*a+3*b)%15]+=q*v
   for a,v in enumerate(rh):h[5*a]+=u*v
   for a,b in it.permutations(p,2):h[(3*(a-b))%15]+=u
   bound=weighted_interval(h,gi15);pairs.append(dict(E6_labels=list(l),family_phases=list(p),E6_root_histogram=rh.tolist(),E6_27_histogram=hh.tolist(),weighted_energy=float(h@g15),weighted_energy_interval=[float(x) for x in bound]))
 target=next(r for r in pairs if r["E6_labels"]==[int(j==i) for j in range(6)] and r["family_phases"]==[0,2,3])
 rank=sum(r["weighted_energy_interval"][1]<target["weighted_energy_interval"][0] for r in pairs)+1
 rank_noncentral=sum(r["weighted_energy_interval"][1]<target["weighted_energy_interval"][0] and r["E6_root_histogram"][0]<72 for r in pairs)+1
 assert len(pairs)==56 and rank==17 and rank_noncentral==11
 assert all(r==target or r["weighted_energy_interval"][1]<target["weighted_energy_interval"][0] or r["weighted_energy_interval"][0]>target["weighted_energy_interval"][1] for r in pairs)
 gi5=g_intervals(5);ideal_bounds=[]
 for r in classes:
  H=9*u*np.array(r["family_root_histogram"])+q*np.array(r["matter_histogram"]);L,U=weighted_interval(H,gi5);ideal_bounds.append((L/9,U/9))
 bi=classes.index(best);assert ideal_bounds[bi][1]<min(g[0] for k,g in enumerate(ideal_bounds) if k!=bi)
 # Family with both independent torsion and E6 order3 holonomies gives only one 27 copy; count.
 pp=(0,2,-2)
 tors=[F(sum(x*y for x,y in zip(pp,r[:3])),10) for r in R]
 both=[r for r,t in zip(R,tors) if ec[r]%1==0 and t%1==0]
 separate=dict(centralizer_8_cartans=8+len(both),mixed_grade_plus=sum(fam(r)==1 for r in both),centralizer_torsion_only=134)
 assert separate==dict(centralizer_8_cartans=44,mixed_grade_plus=9,centralizer_torsion_only=134)
 # Isolate actual prior replay's transverse force. Family-only invariant correction has identically zero normal derivative.
 raw=json.loads(Path(__file__).with_name("transverse_input.json").read_text())
 transverse=[dict(x=r["x"],cost=r["cost"],normal_force=sum(r["family_gradient"]),root_coefficient=r["family_root_coefficient"]) for r in raw]
 assert all(r["normal_force"]< -3.9e-6 for r in transverse)
 for i in range(0,len(transverse),2):assert abs(transverse[i]["normal_force"]-transverse[i+1]["normal_force"])<1e-13
 data=dict(E8_marks=marks.tolist(),full_E8_alcove=e8,ideal_family_classes=classes,ideal_family_best=best,ideal_family_runnerup_gap=sorted(x["ideal_energy"] for x in classes)[1]-best["ideal_energy"],critical_u_over_q=(A+B-2*C)/(18*(A-B)),separate_holonomies=separate,joint_order3_order5=dict(classes=len(pairs),best=sorted(pairs,key=lambda r:r["weighted_energy"])[:3],target=target,target_rank=rank,target_rank_noncentral=rank_noncentral),normal_force_range=[min(r["normal_force"] for r in transverse),max(r["normal_force"] for r in transverse)],transverse=transverse)
 Path(__file__).with_suffix(".json").write_text(json.dumps(data,indent=2)+"\n");print(json.dumps(data))
if __name__=="__main__":main()
