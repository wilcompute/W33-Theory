import numpy as np,json,math
from scipy.linalg import expm
S=json.load(open('/tmp/rocky_m/handle_cut.json'))
rows=[]
for name,r in S.items():
 k=len(r['cuts'])+len(r['contractions']);L=2*k
 J=np.array([math.sqrt((j+1)*(L-j)) for j in range(L)])
 M=J.max();H=np.diag(J/M,1)+np.diag(J/M,-1);end=np.zeros(L+1);end[0]=1;T=math.pi*M/2
 err=0
 for frac in np.linspace(0,1,41):
  t=T*frac;p=math.sin(t/M)**2
  exact=np.array([math.comb(L,j)*p**j*(1-p)**(L-j) for j in range(L+1)])
  obs=abs(expm(-1j*H*t)@end)**2;err=max(err,float(max(abs(exact-obs))))
 assert err<1e-11
 rows.append(dict(pair=name,stages=L+1,geometry_edges=L,tetrahedron_index=k,transfer_time_J_units=T,midpoint_tet_probability=math.comb(L,k)/2**L,endpoint_probability=float(abs((expm(-1j*H*T)@end)[-1])**2),return_probability=float(abs((expm(-2j*H*T)@end)[0])**2),max_Pascal_residual=err))
print(json.dumps(rows,indent=2))
