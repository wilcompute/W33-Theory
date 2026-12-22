import sympy as S,json
f=S.symbols('f'); e=S.symbols('e')
def root_series(a,b,c,order=7):
    # eigenvalue originating from -1, by coefficient recursion
    root=-1
    for j in range(1,order+1):
        # coefficient of new unknown is derivative of E^3-E at -1 =2
        r=S.expand(root**3-root-f*(root**2+(c-a)*root-b)).coeff(f,j)
        root+=S.simplify(-r/2)*f**j
    return S.expand(root)
rows=[]
for q in [3,5,7]:
    p=S.Rational(q,q+1);w=(1-p)/2
    single=root_series(w,p,w,6)
    A=0;B=0
    for s in [-1,1]:
        da=s/(2*S.sqrt(q)*(q+1))
        A+=root_series(w-da,p,w+da,6)
        db=S.Rational(s,q*(q+1))
        B+=root_series(w+db/2,p-db,w+db/2,6)
    diff=S.simplify(A-B)
    prediction=S.Rational(q-3,4*q*q*(q+1)**2)
    assert S.expand(diff).coeff(f,2)==prediction
    rows.append(dict(q=q,single=[str(single.coeff(f,j)) for j in range(1,7)],adjacent_minus_opposite=[str(S.simplify(S.expand(diff).coeff(f,j))) for j in range(1,7)]))
# Numerical finite-f controls with the exact 3x3 compression of both port types.
import numpy as np
def pair(q,f,adj):
    p=q/(q+1); w=(1-p)/2;E=0
    for s in [-1,1]:
        if adj:
            da=s/(2*np.sqrt(q)*(q+1)); a,b,c=w-da,p,w+da
        else:
            db=s/(q*(q+1));a,b,c=w+db/2,p-db,w+db/2
        u=np.sqrt([a,b,c]);E+=np.linalg.eigvalsh(np.diag([-1.,0,1])+f*np.outer(u,u))[0]
    return E
numeric=[]
for q in [3,5,7]:
    for h in [.1,.05,.02,.01]:
        plus=pair(q,h,True)-pair(q,h,False)
        minus=pair(q,-h,True)-pair(q,-h,False)
        numeric.append(dict(q=q,h=h,one_sign=plus,symmetric=(plus+minus)/2,scaled_symmetric=(plus+minus)/2/h**(4 if q==3 else 2)))
# Output single valid JSON (the earlier print is removed by shell).
print(json.dumps(dict(series=rows,finite=numeric),indent=2))
