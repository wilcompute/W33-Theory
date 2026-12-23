"""Exact reduced-character null cone census. For 3∤m, nilpotent thickness is 3.
The character of p_i² is z_i+z_i^-1-2, independent of square-root choice."""
import sympy as s
from itertools import product
import json
x=s.symbols('x')
out=[]
for m in [1,5,7,13,17,19]:
 n=5*m
 fs=s.factor_list(s.Poly(x**n-1,x,modulus=3))[1]
 f=next(f for f,e in fs if f.degree() and all(s.rem(s.Poly(x**(n//q)-1,x,modulus=3),f).degree()>=0 for q in s.factorint(n)))
 d=f.degree()
 def vec(poly):
    return tuple(int(poly.nth(i))%3 for i in range(d))
 powers=[s.Poly(1,x,modulus=3)]
 for i in range(1,n):powers.append((powers[-1]*s.Poly(x,x,modulus=3))%f)
 P=[vec(powers[i]+powers[-i%n]) for i in range(n)]
 counts=0; witnesses=[]; valuation={1:0,2:0,3:0}
 for i,j,k in product(range(n),range(m),range(m)):
    if all((a+b+c)%3==0 for a,b,c in zip(P[i],P[(2*i+5*j)%n],P[(4*i+5*k)%n])):
        counts+=1
        exponents=(i,(2*i+5*j)%n,(4*i+5*k)%n)
        if (i,j,k)!=(0,0,0):
            d1=[0]*d;d2=[0]*d
            for e,q in zip(exponents,(1,2,4)):
                for r,(u,v) in enumerate(zip(vec(powers[e]),vec(powers[-e%n]))):
                    d1[r]=(d1[r]+q*(u-v))%3
                    d2[r]=(d2[r]+q*(q-1)//2*u+q*(q+1)//2*v)%3
            valuation[1 if any(d1) else 2 if any(d2) else 3]+=1
        if len(witnesses)<30:witnesses.append([i,j,k])
 out.append(dict(refinement=m,reduced_characters=n*m*m,field_degree=d,primitive_polynomial=str(f.as_expr()),null_characters=counts,nonzero_null=counts-1,witnesses=witnesses,null_jet_valuations=valuation,spin3_full_css_k=11+sum(k*v for k,v in valuation.items())))
print(json.dumps(out,indent=2))
