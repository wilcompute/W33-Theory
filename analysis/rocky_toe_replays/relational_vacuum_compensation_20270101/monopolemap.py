"""Exact global topology map of parallel E6 circle + two-height subgroup."""
import itertools,json,math
import numpy as np
import sympy as sp
def build():
 f=np.eye(3,dtype=int)*3-1;z=np.zeros(3,dtype=int)
 W=np.array([np.r_[f[i],-f[j],z] for i in range(3) for j in range(3)]+[np.r_[z,f[i],-f[j]] for i in range(3) for j in range(3)]+[np.r_[-f[j],z,f[i]] for i in range(3) for j in range(3)])
 R=np.array([np.concatenate([(f[i]-f[j]) if c==k else z for c in range(3)]) for k in range(3) for i in range(3) for j in range(3) if i!=j]+[s*np.r_[f[i],f[j],f[k]] for i,j,k in itertools.product(range(3),repeat=3) for s in (1,-1)])
 A=np.array(sorted(tuple(x) for x in simple(R)));C=A@A.T//9
 assert sp.Matrix(C).det()==3
 return W,R,A
def components(U):
 seen=set();out=[]
 for i in range(len(U)):
  if i in seen:continue
  todo=[i];seen.add(i);cc=[]
  while todo:
   j=todo.pop();cc.append(j)
   for k,g in enumerate(U):
    if k not in seen and g@U[j]!=0:todo.append(k);seen.add(k)
  out.append(U[cc])
 return sorted(out,key=len)
def simple(U):
 v=np.array([1,3,9,27,81,243,729,2187,6561]);pos=U[U@v>0];S={tuple(z) for z in pos}
 return [x for x in pos if not any(tuple(x-y) in S for y in pos)]
def main():
 W,R,A=build();assert np.all(W@A.T%9==0) and np.all(R@A.T%9==0)
 P=W@A.T//9;Q=R@A.T//9;I=0;J=next(k for k in range(27) if W[k]@W[I]*4==W[I]@W[I]);wt={tuple(w) for w in W}
 ti=np.array([tuple(-W[I]-x) in wt for x in W]);tj=np.array([tuple(-W[J]-x) in wt for x in W]);rows=[]
 for n in itertools.product(range(3),repeat=6):
  p=P@np.array(n)%3;r=Q@np.array(n)%3
  if (r==0).sum()!=18 or p[I]!=p[J] or p[I]==0 or (ti[p==0]&tj[p==0]).sum()!=3:continue
  U=R[(r==0)&(R@W[I]==0)&(R@W[J]==0)]
  tri=components(R[r==0]);sm=components(U)
  assert list(map(len,tri))==[6,6,6] and list(map(len,sm))==[2,6]
  Ts=[simple(t) for t in tri];TT=sp.Matrix(np.array([a for s in Ts for a in s]).tolist())
  trial=np.array([(W@s[0]//9+2*(W@s[1]//9))%3 for s in Ts]).T
  ker_tri=[z for z in itertools.product(range(3),repeat=3) if np.all(trial@np.array(z)%3==0)]
  assert len(ker_tri)==3
  a1=simple(sm[0])[0];a2=simple(sm[1]);Yn=sp.Matrix(np.vstack([W[I],W[J],U])@A.T//9).nullspace()[0]
  ys=np.array([int(x*math.lcm(*[int(z.q) for z in Yn])) for x in Yn]);ys//=math.gcd(*ys.tolist());gy=P@ys
  if gy[(p==0)&~ti&~tj][0]<0:ys=-ys;gy=-gy
  assert np.all(gy[(p==0)&~ti&~tj]==1)
  tr=(W@a2[0]//9+2*(W@a2[1]//9))%3;wk=(W@a1//9)%2
  ker=[(a,b,k) for a,b,k in itertools.product(range(3),range(2),range(6)) if np.all((2*a*tr+3*b*wk+k*gy)%6==0)]
  assert len(ker)==6
  a,b,k=next(z for z in ker if z[2]==1)
  V=sp.Matrix((a2[0]+2*a2[1]).tolist())*sp.Rational(a,3)+sp.Matrix(a1.tolist())*sp.Rational(b,2)+sp.Matrix((ys@A).tolist())/6
  # V is endpoint in Spin cover torus. In E6 its fundamental weight phases integral.
  assert all(x.q==1 for x in sp.Matrix(W.tolist())*V/9)
  coeff=(TT*TT.T).inv()*TT*V;assert TT.T*coeff==V
  m=[x%1 for x in coeff]
  assert all(v.q in [1,3] for v in m) and any(v!=0 for v in m)
  assert all((3*x).q==1 for x in coeff)
  center=[]
  for i in range(3):
   a1,a2=m[2*i:2*i+2]
   c=next((j for j in range(3) if (sp.Rational(j,3)-a1)%1==0 and (sp.Rational(2*j,3)-a2)%1==0),None)
   assert c is not None;center.append(c)
  assert tuple(center) in ker_tri and any(center)
  rows.append(dict(turn=list(n),triangle_kernel=ker_tri,SM_kernel=ker,SM_min_U1=sp.Rational(1,6).__str__(),lift_coroot_coeff=[str(x) for x in coeff],lift_center=center,order=3))
 assert len(rows)==20
 return dict(aligned_cases=len(rows),all_maps_surjective=True,pi1_trinification='Z3',pi1_SM='Z',pi2_first='Z3',pi2_second='3Z embedded in Z',pi1_second_connected_quotient='0',pi2_full='Z',rows=rows)
if __name__=='__main__':print(json.dumps(main(),indent=2))
