"""Finite family phases with the earlier supplied E6 circle and point contact."""
from familypotential import *
from familylock import family_classes
from itertools import permutations
from time import perf_counter

def orbit(base):
 h=np.random.default_rng(0).normal(size=6);pos=R[R@h>0]
 simp=[p for p in pos if not any(abs(p-a-b).max()<1e-9 for i,a in enumerate(pos) for b in pos[:i])]
 seen={tuple(np.round(base,6)):base};new=[base]
 while new:
  arr=np.array(new);new=[]
  for root in simp:
   for y in arr-2*(arr@root)[:,None]/(root@root)*root:
    key=tuple(np.round(y,6))
    if key not in seen:seen[key]=y;new.append(y)
 return np.array(list(seen.values()))
def fit(v,x,start):
 return minimize(lambda t:(v(np.r_[t,x])[0]/K,v(np.r_[t,x])[1][:6]/K),start,jac=True,method='BFGS',options={'gtol':1e-8,'maxiter':500})
def run():
 rng=np.random.default_rng(11);starts=rng.uniform(-9,9,(60,6));ev=evaluator(0,1,5,N=32)
 out=[]
 costs=(.0018,.0045,.01);vc={c:evaluator(c,1,5,N=32) for c in costs}
 sps={c:splines(c) for c in costs}
 for p in family_classes():
  t0=perf_counter();ff=np.array(p[:2],float)/5
  sol=[fit(ev,ff,s) for s in starts];sol.sort(key=lambda o:o.fun)
  b=sol[0];base=b.x
  # Weyl orbit selects contact at each class. Also include next two distinct free minima.
  other=[];last=b.fun
  for q in sol[1:]:
   if q.fun>last+1e-5:other.append(q.x);last=q.fun
   if len(other)>=2:break
  T=orbit(base);ph=T@W.T/(2*np.pi)
  for pp in sorted(set(permutations(p))):
   x=np.array(pp[:2],float)/5;X=np.r_[x,-x.sum()]
   for c in costs:
    E=np.zeros(len(T))
    for i,j,sp in sps[c]:
     for a,b in zip(i,j):E+=sp((ph[:,a]+X[b])%1)
    st=[];last=-np.inf
    for i in np.argsort(E):
     if E[i]>last+1e-11:st.append(T[i]);last=E[i]
     if len(st)==8:break
    ss=[fit(vc[c],x,s)for s in st+other+list(starts[:8])]
    o=min(ss,key=lambda r:r.fun); z=np.r_[o.x,x];forces,light=count(z)
    out.append(dict(phases=list(pp),class_phases=list(p),cost=c,energy=float(o.fun*K),free_energy=float(sol[0].fun*K),forces=forces,light=light,gradient=float(np.linalg.norm(vc[c](z)[1][:6])),orbit=len(T),other_free=len(other)))
  print(p,'best',min(r['energy'] for r in out if r['class_phases']==list(p)),'sec',round(perf_counter()-t0,2),flush=True)
 Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n")
 for c in costs:
  Q=sorted((r for r in out if r['cost']==c),key=lambda r:r['energy']);print('cost',c,*Q[:3],sep='\n')
if __name__=='__main__':run()
