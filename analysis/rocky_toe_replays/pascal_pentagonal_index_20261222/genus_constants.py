from math import sqrt, pi, log, exp
import json
# partial sums over m= +/-1 and +/-7 mod24
s=0.; N=2000000
for n in range(4,N):
    if n%12 in (0,3,4,7):
        m=2*n-7;s+=1/(m*m)
exact=pi*pi*(8+5*sqrt(2))/144
assert 0<exact-s<1/(N-4)
# log of the 12-step central difference: sum of shifted one-step second differences
rows=[]
for n in (24,120,1200,12000,120000,1200000):
    a=sum((12-abs(j))*(n+j)*log(1+1/(n+j)) for j in range(-11,12))/144
    rows.append([n,exp(a)])
    assert abs(exp(a)-exp(1))<.1
phi=(1+sqrt(5))/2
f=[0,1]
for j in range(2,301):f.append(f[-1]+f[-2])
ratios=[(n,f[n+12]/f[n]) for n in (4,12,24,48,96,240)]
assert abs(ratios[-1][1]-(161+72*sqrt(5)))<1e-10
print(json.dumps({"genus_resolvent":{"partial":s,"exact":exact,"pi_recovered":12*sqrt(s/(8+5*sqrt(2))),"rungs_below_n":N,"truncation_error":exact-s},"Euler_e_12_step":rows,"phi_to_12":phi**12,"Fibonacci_12_step":ratios},indent=2))
