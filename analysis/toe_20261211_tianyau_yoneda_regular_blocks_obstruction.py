"""Complete singular regular blocks and identify first possible
higher obstruction on smooth all-three-arrow cubic critical locus.
No computation of actual A-infinity m5; explicitly a necessary test."""
import itertools as it,numpy as np,sympy as sp
from toe_20261211_tianyau_exact_cyclotomic_yoneda import pencils,K,w,ar,zz,eye,rank,rr,null,inv,dm,mm,min_indices
t=sp.symbols('t');ext=K.ext.as_expr()
interp=inv(ar([[a**b for b in range(7)] for a in range(7)]))
def minor_poly(V,r,c):
 vals=ar([dm((V[0]+a*V[1])[np.ix_(r,c)]).det() for a in range(7)])
 q=mm(interp,vals[:,None])[:,0]
 return sp.Poly(sum(K.to_sympy(v)*t**b for b,v in enumerate(q)),t,extension=ext)
for i in range(3):
 V=pencils[i,i];ri=min_indices(V);li=min_indices(V.transpose(0,2,1));reg=6-sum(ri)-sum(li)
 # Normal rank6, all rank6 minors gcd = regular determinant.
 # Rank at infinity6, so degree must equal regular size.
 # Start with a nonzero minor at t=0, stop once degree reg reached.
 cols=rr(V[0])[1];rows=rr(V[0][:,cols].T)[1];P=minor_poly(V,rows,cols);assert not P.is_zero
 k=1
 for r,c in it.product(it.combinations(range(8),6),repeat=2):
  if P.degree()==reg:break
  if tuple(r)==tuple(rows) and tuple(c)==tuple(cols):continue
  q=minor_poly(V,r,c);k+=1
  if not q.is_zero:P=sp.gcd(P,q).monic()
 assert P.degree()==reg
 print('diagonal',i,'regular determinant factors',[(f.degree(),m) for f,m in sp.factor_list(P)[1]],'minors evaluated',k,flush=True)
 for f,m in sp.factor_list(P)[1]:
  if f.degree()!=1:continue
  root=K.from_sympy(-f.nth(0)/f.nth(1));N=V[0]+V[1]*root
  # Local Smith exponents from jet equations. The two free
  # right singular directions contribute 2d to truncated nullity.
  nums=[]
  for d in range(1,m+1):
   T=zz((8*d,8*d))
   for j in range(d):
    T[8*j:8*j+8,8*j:8*j+8]=N
    if j:T[8*j:8*j+8,8*j-8:8*j]=V[1]
   h=8*d-rank(T)-2*d;nums.append(h)
   if h==m:break
  print('regular root',K.to_sympy(root),'elementary-divisor nullities',nums,flush=True)
 # On open c with normal rank6, both kernels dimension2.
 # Derivative pairing vanishes for every left-right kernel pair.
 L=null(V[0].T)[0];R=null(V[0])[0]
 assert L.shape==R.shape==(8,2)
 assert not np.any(mm(mm(L.T,V[1]),R))
 a=L[:,0];b=R[:,0]
 # Hessian of cubic at (a,b,c=(1,0)).
 H=zz((18,18));H[:8,8:16]=V[0];H[8:16,:8]=V[0].T
 for j in range(2):
  H[:8,16+j]=V[j]@b;H[8:16,16+j]=V[j].T@a
 H[16:,:16]=H[:16,16:].T
 assert rank(H)==12
 print('smooth affine cubic critical locus dimension6, Hessian rank12; quotient by two complex gauge scalings dimension4')
 # F-flat under independent rescaling. For tree-level positive
 # metrics choose ||a||²=||b||²=||c||² at FI zero. Off wall
 # D vector targets sum0; solve norm differences by common offset.
 aa=float(sum(abs(complex(K.to_sympy(x)))**2 for x in a))
 bb=float(sum(abs(complex(K.to_sympy(x)))**2 for x in b))
 for q in [0.,.01,.5]:
  # D=(A-C,B-A,C-B) and required = (2q,-q,-q).
  z=1.;A=z+2*q;B=z+q;C=z
  assert np.allclose([A-C,B-A,C-B],[2*q,-q,-q])
  print('FI q',q,'positive norm-squared target',(A,B,C),'rescalings',(np.sqrt(A/aa),np.sqrt(B/bb),np.sqrt(C)))
 # Charged monomials have equal arrow counts. At fixed neutral
 # moduli W=W3+W6+... . On smooth critical locus, holomorphic
 # Morse-Bott normal elimination for W(t y)/t³ gives effective
 # t³ W6|_C+O(t⁶). Necessary d(W6|_C)=0, hence W6=0 by Euler
 # along radial tangent. An allowed sextic need not satisfy it:
 j=next(k for k,x in enumerate(a) if x);l=next(k for k,x in enumerate(b) if x)
 assert a[j]**2*b[l]**2
 print('allowed toy sextic (a_%d b_%d c0)^2 nonzero at witness: cubic flatness not protected by charge alone'%(j,l))
print('PASS full regular determinant controls, smooth cubic F/D branch and explicit first higher-order obstruction test; actual sextic not computed')
