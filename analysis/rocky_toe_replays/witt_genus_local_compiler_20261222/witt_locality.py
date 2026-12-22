"""Sharp fixed-index-width parity obstruction and finite difference Jacobi control."""
import itertools, math, json
R=[]
# for interval at m..m+r, any transition difference vector delta of positions in {-1,0,1}
# with odd sum and charge conserved must start at m=-sum i delta / sum delta.
for r in range(1,11):
    starts=set(); odd=0; witness=None;maxmode=0
    for a in itertools.product((-1,0,1),repeat=r+1):
        d=sum(a)
        if d%2==0:continue
        q=-sum(i*x for i,x in enumerate(a))
        if q%d:continue
        m=q//d
        if m<1:continue
        starts.add(m);odd+=1
        top=max(m+i for i,x in enumerate(a) if x)
        if top>maxmode:maxmode=top;witness=[m,list(a)]
    R.append({'width':r,'max_start':max(starts,default=0),'max_mode_touched':maxmode,'charge_preserving_odd_differences':odd,'witness':witness})
# Jacobi failure of naive derivative sin angle, on low signed or positive mode algebra.
def jac(F,i,j,k):return F(i,j)*F(i+j,k)+F(j,k)*F(j+k,i)+F(k,i)*F(k+i,j)
J=[]
for N in [32,64,128,256,512,1024]:
    h=2*math.pi/N;f=lambda i,j:(math.sin(h*j)-math.sin(h*i))/h
    v=jac(f,1,2,3)
    J.append({'N':N,'Jacobi_123':v,'scaled':v/h**2})
assert all(jac(lambda i,j:j-i,i,j,k)==0 for i,j,k in itertools.product(range(1,20),repeat=3))
print(json.dumps({'bounded_interval':R,'finite_difference':J,'exact_Witt_Jacobi_triples':19**3},indent=2))
